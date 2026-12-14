"""Ensure passive retry gating never launches on task content or before resets."""
import json,sqlite3,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import watch_lithuanian_limits as watcher
from watch_lithuanian_limits import apply_event,observed_limit,reset_time,command

class RetryPolicy(unittest.TestCase):
    def test_content_and_subagent_errors_are_not_top_level_limits(self):
        state={}
        apply_event(state,{'type':'response_item','payload':{'type':'custom_tool_call_output','output':'usage limit exceeded'}},100)
        self.assertNotIn('pending',state)
        self.assertFalse(observed_limit({'type':'error','message':'network disconnected'}))
        self.assertFalse(observed_limit({'type':'error','codexErrorInfo':'usageLimitExceeded','will_retry':True}))
    def test_wait_for_all_exhausted_windows(self):
        state={}
        apply_event(state,{'type':'event_msg','payload':{'type':'token_count','rate_limits':{'primary':{'used_percent':100,'resets_at':2000},'secondary':{'used_percent':100,'resets_at':9000}}}},100)
        apply_event(state,{'type':'event_msg','payload':{'type':'error','codexErrorInfo':'usageLimitExceeded','turn_id':'one'}},100)
        self.assertEqual(state['pending']['retryAt'],9060)
    def test_unknown_reset_backs_off_for_an_hour(self):
        self.assertEqual(reset_time({},100),3700)
        self.assertEqual(reset_time({'primary':{'usedPercent':100,'resetsAt':None}},100),3700)
    def test_new_work_cancels_pending_resume(self):
        for kind in ['task_started','turn_started','user_message']:
            state={'pending':{'retryAt':2000}}
            apply_event(state,{'type':'event_msg','payload':{'type':kind}},100)
            self.assertNotIn('pending',state)
        state={'pending':{'retryAt':2000}}
        apply_event(state,{'type':'event_msg','payload':{'type':'item_completed','item':{'type':'commandExecution'}}},100)
        self.assertNotIn('pending',state)
    def test_same_thread_no_model_account_or_bypass_override(self):
        args=command()
        self.assertIn('01a21eba-697b-7cf2-bb97-81fd2bd462f0',args)
        self.assertEqual(args[args.index('-s')+1],'workspace-write')
        self.assertEqual(args[args.index('-a')+1],'on-request')
        self.assertNotIn('--model',args)
        self.assertFalse(any('bypass' in a for a in args))
    def test_history_identity_and_account_home_are_required(self):
        with tempfile.TemporaryDirectory() as folder:
            home=Path(folder);history=home/'session.jsonl';history.write_text(json.dumps({'type':'session_meta','payload':{'id':watcher.THREAD}})+'\n',encoding='utf8')
            with sqlite3.connect(home/'state_5.sqlite') as db:
                db.execute('create table threads(id text,rollout_path text,archived integer)');db.execute('insert into threads values(?,?,0)',(watcher.THREAD,str(history)))
            db.close()
            with patch.object(watcher,'HOME',home):
                self.assertEqual(watcher.history(),history.resolve())
                history.write_text(json.dumps({'type':'session_meta','payload':{'id':'another-thread'}})+'\n',encoding='utf8')
                with self.assertRaisesRegex(RuntimeError,'identity'):watcher.history()
                with sqlite3.connect(home/'state_5.sqlite') as db:db.execute('update threads set rollout_path=?',(str(home.parent/'outside.jsonl'),))
                db.close()
                with self.assertRaisesRegex(RuntimeError,'outside'):watcher.history()
    def test_temporary_database_failure_never_resumes(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);history=root/'session.jsonl';history.write_text('{}\n',encoding='utf8')
            with patch.object(watcher,'OUT',root),patch.object(watcher,'history',side_effect=[history,sqlite3.OperationalError('temporarily unavailable')]),patch.object(watcher.subprocess,'run') as launch:
                watcher.run(once=True);launch.assert_not_called()
            self.assertEqual(json.loads((root/'status.json').read_text())['status'],'waiting_for_history')
    def test_rebinding_starts_at_end_without_replaying_old_limit(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);first=root/'first.jsonl';second=root/'second.jsonl';first.write_text('{}\n');second.write_text(json.dumps({'type':'event_msg','payload':{'type':'error','codexErrorInfo':'usageLimitExceeded'}})+'\n')
            with patch.object(watcher,'OUT',root),patch.object(watcher,'history',side_effect=[first,second]),patch.object(watcher.subprocess,'run') as launch:
                watcher.run(once=True);launch.assert_not_called()
            state=json.loads((root/'status.json').read_text());self.assertIn('historyReboundAt',state);self.assertNotIn('pending',state)

if __name__=='__main__':unittest.main()
