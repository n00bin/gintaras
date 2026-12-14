"""Preserve112px cues while fitting selected-role panels below sticky lesson goals."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8');old='#stage .chat.lv-context-chat.lv-reviewed-cues .qc-role-visual{height:120px}';assert old in s;s=s.replace(old,old.replace('120','112'));at=s.index('.lv-panel p{');s=s[:at]+'''@media(max-height:660px){#stage .chat.lv-stair-chat.lv-context-chat.lv-reviewed-cues{gap:4px}#stage .chat.lv-context-chat.lv-reviewed-cues .lv-panel{padding:4px;margin:2px 0}#stage .chat.lv-context-chat.lv-reviewed-cues .lv-panel>p.lv-essential{margin:2px 0}}
'''+s[at:];p.write_text(s,encoding='utf8');print('Fitted reviewed cue panels without reducing112px illustrations.')
