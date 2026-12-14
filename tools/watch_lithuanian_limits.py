"""Resume this user's existing task after an observed limit resets, using the same account.

Passive until a new top-level usage-limit error appears in this thread's history.
No model/account changes, quota resets, approval bypasses or deployment commands.
Create output/lithuanian-limit-watcher/STOP to stop monitoring.
"""
import argparse,datetime,json,os,re,shutil,sqlite3,subprocess,time
from contextlib import closing
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HOME=Path('C:/Users/N00Bin/.codex')
THREAD='01a21eba-697b-7cf2-bb97-81fd2bd462f0'
OUT=ROOT/'output/lithuanian-limit-watcher'
PROMPT='Continue the authorized Lithuanian reference work in G:/ai_projects/gintaras. Read docs/review/lithuanian-release-loop-2026-11-29.json and current files first. Implement the next unfinished teaching, image or story improvement; test and repair it. Preserve CEFR, SRS, IDs and earned progress. Use existing authorized judges when available. Keep working through the documented queue. Do not deploy or claim fluency or final approval without evidence. Keep the user updated. This continuation was requested by the user after a usage limit reset; retain this thread model, account and permission settings.'

def observed_limit(payload):
    if payload.get('type')!='error' or payload.get('will_retry') is True:return False
    code=payload.get('codex_error_info',payload.get('codexErrorInfo',''))
    if isinstance(code,dict):code=code.get('type','')
    return code in ('usageLimitExceeded','rateLimitExceeded') or bool(re.search(r'\b(usage limit|rate limit|quota exceeded)\b',str(payload.get('message','')),re.I))

def reset_time(rates,now):
    windows=[rates.get(name) for name in ('primary','secondary')]
    exhausted=[w for w in windows if isinstance(w,dict) and w.get('used_percent',w.get('usedPercent',0))>=100]
    resets=[w.get('resets_at',w.get('resetsAt')) for w in exhausted]
    # Unknown reset: no tight polling of the model; wait at least an hour per failure.
    return max([now+3600] if not resets or any(not isinstance(t,(int,float)) for t in resets) else [now+60,*[t+60 for t in resets]])

def apply_event(state,event,now):
    if event.get('type')!='event_msg':return
    p=event.get('payload') or {};kind=p.get('type')
    if kind=='token_count' and isinstance(p.get('rate_limits'),dict):state['rates']=p['rate_limits']
    if kind in ('task_started','turn_started','user_message'):
        state.pop('pending',None)
    if observed_limit(p):
        # Error text itself is not saved, interpreted as commands or used as shell input.
        state['pending']={'observedAt':now,'retryAt':reset_time(state.get('rates',{}),now),'turnId':p.get('turn_id')}
    # Work after an error means the app recovered by itself. Do not launch a duplicate.
    if kind=='item_completed' and state.get('pending'):
        item=p.get('item') or {}
        if item.get('type') in ('agentMessage','commandExecution','mcpToolCall'):state.pop('pending',None)

def history():
    with closing(sqlite3.connect((HOME/'state_5.sqlite').as_uri()+'?mode=ro',uri=True,timeout=5)) as db:
        row=db.execute('SELECT rollout_path,archived FROM threads WHERE id=?',(THREAD,)).fetchone()
    if not row or row[1]:raise RuntimeError('Task is missing or archived; watcher will not resume it')
    # SQLite may return a Windows extended-length path for the same account folder.
    path=Path(str(row[0]).removeprefix('\\\\?\\')).resolve()
    if HOME.resolve() not in path.parents:raise RuntimeError('Task history is outside this account home')
    with path.open('r',encoding='utf8') as stream:meta=json.loads(stream.readline())
    if meta.get('type')!='session_meta' or (meta.get('payload') or {}).get('id')!=THREAD:raise RuntimeError('Task history identity does not match this thread')
    return path

def transient_history_error(error):
    return isinstance(error,(sqlite3.OperationalError,FileNotFoundError,PermissionError))

def command():
    cli=shutil.which('codex.cmd')
    if not cli:raise RuntimeError('Codex CLI is unavailable')
    return [cli,'-C',str(ROOT),'-s','workspace-write','-a','on-request','exec','resume',THREAD,'--json','-']

def save(state):
    state['updatedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    temp=OUT/'status.tmp';temp.write_text(json.dumps(state,indent=2)+'\n',encoding='utf8');temp.replace(OUT/'status.json')

def run(once=False):
    OUT.mkdir(parents=True,exist_ok=True)
    # Holding the lock file descriptor prevents a second watcher on Windows.
    import msvcrt
    with (OUT/'watcher.lock').open('a+b') as lock:
        lock.seek(0);lock.write(b'0');lock.flush();lock.seek(0)
        try:msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        except OSError:raise RuntimeError('This task already has a watcher')
        path=history();offset=path.stat().st_size;partial=b''
        state={'pid':os.getpid(),'threadId':THREAD,'status':'monitoring','startsAtHistoryEnd':True,'retryPolicy':'Observed top-level limit only; wait for reported reset plus 60 seconds, or one hour if unknown. Same thread/model/account/permissions.','rates':{}}
        save(state)
        while not (OUT/'STOP').exists():
            try:
                current=history()
                if current!=path:
                    # The same-account database and session header identify the new history.
                    # Start at its end, discard an older pending retry and never replay old limits.
                    path=current;offset=path.stat().st_size;partial=b'';state.pop('pending',None)
                    state['historyReboundAt']=time.time()
                with path.open('rb') as stream:
                    if stream.seek(0,2)<offset:raise RuntimeError('Task history was truncated')
                    stream.seek(offset);chunk=stream.read(4*1024*1024);offset=stream.tell()
                if chunk:
                    partial+=chunk;lines=partial.split(b'\n');partial=lines.pop()
                    for line in lines:
                        try:apply_event(state,json.loads(line),time.time())
                        except (ValueError,TypeError):pass
                pending=state.get('pending');state['status']='waiting_for_reset' if pending else 'monitoring'
                if pending and time.time()>=pending['retryAt'] and time.time()-path.stat().st_mtime>=90:
                    # Remove before launch. A later failure must produce a new limit event.
                    state.pop('pending');state['status']='resuming';state['lastResumeAt']=time.time();save(state)
                    env=os.environ.copy();env['CODEX_HOME']=str(HOME)
                    result=subprocess.run(command(),input=PROMPT,text=True,encoding='utf8',env=env,cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
                    state['lastResumeExitCode']=result.returncode
                    # The next pass reads this run's events. No new model call without another limit.
                save(state)
            except Exception as error:
                if transient_history_error(error):
                    # No model call while the authoritative history is unavailable.
                    state['status']='waiting_for_history';state['lastHistoryError']=type(error).__name__;save(state)
                    if once:break
                    time.sleep(30);continue
                state['status']='stopped_error';state['error']=str(error);save(state);return
            if once:break
            time.sleep(30)
        if (OUT/'STOP').exists():state['status']='stopped_by_user';save(state)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--once',action='store_true');parser.add_argument('--dry-run',action='store_true');args=parser.parse_args()
    if args.dry_run:print(json.dumps({'historyExists':history().exists(),'command':command(),'willSubmitNow':False,'stopFile':str(OUT/'STOP')}))
    else:run(args.once)
