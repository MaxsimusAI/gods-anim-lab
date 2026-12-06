# gen_retakes1.py: retake round 1 of task 279 -> retakes1.json. Each retake changes ONE thing of the take-1 prompt
# (skill P2) for a named defect; refusals (copyright) are reworded neutrally.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'prompts.json'), encoding='utf-8'))
R = {}
def ch(clip, old, new, why):
    s = P[clip]; assert old in s, (clip, old); R[clip] = {'prompt': s.replace(old, new), 'why': why}

ch('cleopatra_bt_atk', 'thrusts the staff forward at chest height;',
   'tilts the staff forward so that the cobra head strikes down toward the viewer at the height of her chest, the staff staying close to her body;',
   'take 1: staff held level at full length into both side edges for about 1 s (C4, B5)')
ch('joan_bt_sup', 'Release: she drives the point of the sword into the ground in front of her and holds the hilt like a cross, bowing her head;',
   'Release: she turns the sword so the blade points down, drives its point into the ground in front of her knee and rests both hands on the hilt, bowing her head;',
   'take 1: blade held upright above her head, cut by the top edge for about 1 s (B5)')
ch('joan_bt_hyp', 'Wind-up, the first second: she bends her knees, lifts the longsword with both hands and holds it upright in front of her face, the hilt like a cross before her eyes.',
   'Wind-up, the first second: she bends her knees and draws the longsword back low beside her hip with both hands, the blade pointing behind her.',
   'take 1: blade held upright above her head, cut by the top edge for about 0.6 s (B5)')
ch('redhood_bt_atk', 'The green light stays on the blade.', 'The green light stays on the blade: no beam flies away from it.',
   'take 1: a green beam crossed the whole frame into both side edges (C3)')
ch('redhood_bt_hyp', 'Release: she springs up with a push of her legs and swings', 'Release: she rises from the crouch with a push of her legs and swings',
   'take 1: she jumped, head and cape out of the top edge for about 0.6 s (D3, B5)')
ch('liquidator_bt_atk', 'Recovery, the rest of the clip: the barrels slow down,', 'The muzzles show only small orange sparks, no big flash. Recovery, the rest of the clip: the barrels slow down,',
   'take 1: a white starburst muzzle flash over his whole body (A3)')
ch('heartqueen_bt_sup', 'she bends her knees and flicks the fan of cards toward the viewer, the cards glow crimson and dissolve into red sparkles that fade near her hand.',
   'she bends her knees and fans the cards out in front of her chest, the cards glow crimson and dissolve into red sparkles that fade near her hand.',
   'take 1: cards flew at the camera, grew huge and covered her body in a white flash (A1, A3)')
ch('circe_bt_sup', 'The violet light stays on the wand.', 'The violet light stays small, on the tip of the wand: no rings around her body.',
   'take 1: big violet rings around her body and a horizontal light streak at the wand (C3, A3)')
ch('catthief_bt_atk', 'three plum-violet streaks of light follow the claws and fade.', 'three short plum-violet streaks of light follow the claws and fade; the streaks stay close to her hand.',
   'take 1: violet beams crossed the whole frame into both side edges (C3)')
ch('catthief_bt_hyp', 'plum-violet streaks of light follow the claws and fade.', 'short plum-violet streaks of light follow the claws and fade close to her hands.',
   'take 1: violet beams crossed the frame into the side edges (C3)')
ch('beast_bt_hyp', 'Release: he springs up with a push of his legs and slashes', 'Release: he rises from the crouch with a push of his legs and slashes',
   'take 1: he jumped and flipped, out of the top edge, back to the viewer (D2, D3)')
# refusals (Kling: copyright restriction on the result) -> neutral wording
for s in ('atk', 'sup', 'hyp'):
    c = f'hippolyta_bt_{s}'
    R[c] = {'prompt': P[c].replace('An Amazon queen with a long black braid, a gold diadem,', 'A Greek warrior woman with a long black braid, a gold headband,').replace('Release: she springs up with a push of her legs', 'Release: she rises from the crouch with a push of her legs'),
            'why': 'take 1 refused by Kling (copyright restriction): reworded neutrally'}
R['mulan_bt_idle'] = {'prompt': P['mulan_bt_idle'].replace('A Chinese warrior woman with a long black ponytail', 'A young warrior woman with a long black ponytail'),
                      'why': 'take 1 refused by Kling (copyright restriction): reworded neutrally'}
json.dump(R, open(os.path.join(HERE, 'retakes1.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump({k: v['prompt'] for k, v in R.items()}, open(os.path.join(HERE, 'retakes1_prompts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(R), 'retakes')
