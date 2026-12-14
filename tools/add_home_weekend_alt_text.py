import json
from pathlib import Path

path = Path(__file__).with_name('dialogue_cue_alt_text.json')
alts = json.loads(path.read_text(encoding='utf-8'))
new = {
    'rain-cold-v6': 'Rain cloud and cool thermometer beside a person outdoors.',
    'flat-compliment-v6': 'Guest looking around a furnished flat with a positive speech bubble.',
    'room-layout-v6': 'Simple floor plan showing the flat rooms and doorway.',
    'bathroom-question-v6': 'Guest asking where the bathroom is; no location is marked.',
    'tea-accept-cold-v6': 'Guest accepts a warm cup of tea.',
    'tea-offer-v6': 'Host offers a cup of tea to the guest.',
    'coffee-request-v6': 'Guest asks for a cup of coffee.',
    'cold-room-v6': 'Open window with cool air entering the room.',
    'close-window-v6': 'Hand reaching to close an open window.',
    'dark-room-v6': 'Dark room with an unlit ceiling lamp.',
    'light-switch-v6': 'Hand reaching for a wall light switch.',
    'tired-happy-choice-v6': 'Two separate faces show tired and happy moods.',
    'hospitality-close-v6': 'Guest and host exchanging a friendly goodbye.',
    'weekend-question-v6': 'Calendar and leisure symbols beside a question bubble.',
    'basketball-like-v6': 'Basketball beside a positive reaction symbol.',
    'basketball-dislike-v6': 'Basketball beside a negative reaction symbol.',
    'hobby-options-v6': 'Books, travel and cooking shown as weekend activities.',
    'music-listen-v6': 'Person listening to music through headphones.',
    'music-like-v6': 'Music notes beside a positive reaction symbol.',
    'music-question-v6': 'Music notes beside a question bubble.',
    'saturday-concert-v6': 'Concert stage and Saturday calendar symbol.',
    'cinema-invite-v6': 'Two cinema tickets and an invitation speech bubble.',
    'time-offer-v6': 'Clock faces mark seven and eight o’clock as choices.',
    'counter-time-v6': 'Clock faces mark the proposed times of eight and seven.',
    'accept-seven-v6': 'Clock marking seven beside an agreement check mark.',
    'cafe-meeting-v6': 'Cafe marker shown separately from a cinema building.',
    'cinema-goodbye-v6': 'Two people ending a conversation about a cinema plan.',
    'saturday-late-message-v6': 'Phone message and Saturday clock approaching seven.',
}
missing = [key for key in new if key not in alts]
for key, value in new.items():
    if key in alts and alts[key] != value:
        raise SystemExit(f'Existing alt text differs: {key}')
    alts[key] = value
path.write_text(json.dumps(alts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'Added {len(missing)} reviewed alternatives')
