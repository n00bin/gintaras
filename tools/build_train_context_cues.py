"""Unbound editable train-context diagrams; no native reply or timetable answers."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import wrap,group,path,question,NAVY,TEAL,AMBER,CORAL,CREAM

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'docs/art-direction/train-context'
OUT=ROOT/'output/train-context-art-review'

def case():
 return path('M23 39V12h54v27M0 39h100v78H0Z',NAVY,7,AMBER)+path('M0 70h100M44 64h13v17H44Z',NAVY,6)
def yes_seat():
 return path('M145 81h142v188H145ZM145 269h194v66H145ZM151 337v89M328 337v89',NAVY,12,TEAL)+path('m326 140 32 32 61-72',TEAL,17)+path('M61 250h65m-22-22 22 22-22 22',CORAL,12)
def why_tired():
 return '<circle cx="210" cy="282" r="119" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="10"/>'+path('M139 260q22 25 44 0M238 260q22 25 44 0',NAVY,8)+ '<ellipse cx="210" cy="331" rx="19" ry="28" fill="'+NAVY+'"/>'+question(326,56,.9)
def workplace():
 return group(case(),66,266,1.45)+path('M321 394q-106-114-39-182 41-39 83 0 65 65-44 182Z',NAVY,8,TEAL)+question(291,231,.55)
def job_search():
 return group(case(),69,258,1.5)+'<circle cx="307" cy="167" r="88" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="14"/>'+path('m368 231 74 83',TEAL,24)+question(275,113,.57)
def interesting():
 return group(case(),113,253,2)+path('m317 64 18 49 52 2-41 32 14 51-43-29-42 29 14-51-41-32 52-2Z',NAVY,7,AMBER)+path('M104 111v53M78 137h52M391 334v47M367 357h48',TEAL,10)
def finish_unknown():
 return group(case(),64,302,1.25)+'<circle cx="318" cy="182" r="112" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="10"/>'+question(282,120,.75)+path('M318 54v18M318 291v18M190 182h18M428 182h18',TEAL,9)+path('M218 383h161m-21-21 21 21-21 21M395 344v79',CORAL,12)
def stop_farewell():
 return path('M76 190h214v169H76ZM99 215h66v64H99ZM197 215h66v64H197Z',NAVY,10,TEAL)+path('M100 360v32M266 360v32M66 401h247',NAVY,12)+path('M335 171v230M336 188h83v64h-83Z',NAVY,9,AMBER)+path('M183 71h177v75h-88l-32 28v-28h-57Z',NAVY,8,CREAM)+path('m242 104 15 15 35-39',TEAL,10)

SCENES={
 'train-seat-permission-v1':(yes_seat(),'Allow the incoming passenger to use the free seat in this authored train scene. Check and arrow assign permission, not a real seat reservation or whole reply.'),
 'train-fatigue-why-v1':(why_tired(),'Agnė has said she is tired; ask why. The face is a fatigue mnemonic, not a diagnosis. No work, hospital or duration cause is supplied before her next reply.'),
 'train-workplace-question-v2':(workplace(),'Ask the location of Agnė’s work. Briefcase plus location question stays unknown; no hospital, nurse or address is supplied before incoming audio. V2 moves the question fully inside the location pin for small-screen legibility.'),
 'train-job-search-v1':(job_search(),'Choose a fictional looking-for-work practice role. Search and briefcase do not establish the learner’s real employment or alter their saved profile.'),
 'train-interesting-work-v1':(interesting(),'Assigned positive/interesting work reaction in the chosen practice branch. A star is a mnemonic; it does not imply the learner’s real job satisfaction.'),
 'train-work-finish-question-v1':(finish_unknown(),'Ask for the unknown time when Agnė finishes work. Clock has no hands, numerals, twelve-hour duration or proposed answer. Duration/finish-time mismatch must be explained after her reply, never by this leading cue.'),
 'train-stop-farewell-v1':(stop_farewell(),'Agnė reaches her train stop and the exchange closes warmly. Train, platform marker and positive speech reaction do not supply a shift end, duration, elapsed twenty-minute answer or real travel timetable.')
}

def main():
 FOLDER.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True);rows=[]
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport=dict(width=512,height=512))
  for name,(body,meaning) in SCENES.items():
   stem='lt-context-'+name;svg=FOLDER/(stem+'.svg');png=FOLDER/(stem+'.png');code=wrap(body)
   if svg.exists() or png.exists():assert svg.exists() and png.exists() and svg.read_text(encoding='utf8')==code,stem
   else:
    svg.write_text(code,encoding='utf8');p.set_content('<style>html,body{margin:0;background:transparent}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
   rows.append(dict(id=stem,native_source=svg.relative_to(ROOT).as_posix(),master=png.relative_to(ROOT).as_posix(),meaning=meaning,candidate_asset='pics/art-v2/'+stem+'.webp',status='authoring-preview',review_status='pending',generator='editable native SVG rendered in Chrome'))
  b.close()
 (OUT/'candidates.json').write_text(json.dumps(dict(assets=rows,approval='pending',production_bindings_changed=False),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(previews=len(rows),production_bindings_changed=False)))

if __name__=='__main__':main()
