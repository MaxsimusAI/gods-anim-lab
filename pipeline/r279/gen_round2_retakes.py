# gen_round2_retakes.py: retakes of round 2 (task 279), each for a named defect -> round2_retakes_prompts.json
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R2 = json.load(open(os.path.join(HERE, 'round2_prompts.json'), encoding='utf-8'))
R = {}
WHY = {}
# liquidator_bt_hyp take 1: only one grenade leaves the picture, then he turns side-on and stays turned
s = R2['liquidator_bt_hyp']
a = s.index('Release:'); b = s.index('Recovery,')
R['liquidator_bt_hyp'] = s[:a] + ('Release: he steps forward and lobs the grenade overhand in a high arc out of the top of the picture; '
    'at once he pulls a second grenade from the bandolier and lobs it the same way, and then a third, three quick overhand throws one after another, '
    'his knees bending and his shoulders turning with each throw while his chest keeps facing the viewer. ') + s[b:]
WHY['liquidator_bt_hyp'] = 'take 1: one grenade only, then he turns side-on (Maxim/main asked for 2-3 grenades)'
json.dump(R, open(os.path.join(HERE, 'round2_retakes_prompts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump(WHY, open(os.path.join(HERE, 'round2_retakes_why.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(R), 'retakes')
