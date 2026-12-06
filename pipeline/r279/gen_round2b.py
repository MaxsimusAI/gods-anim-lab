# gen_round2b.py: round 2b of task 279 (acceptance check of the coordinator, 07.12) -> round2b_prompts.json
# seeker_bt_atk: the old strike snaps into a crouch between sheet frames 3 and 4 (Maxim: «дерганые»);
# liquidator_bt_hyp: frames 14-18 of round 2 throw to screen-left and turn away from the enemies.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'prompts.json'), encoding='utf-8'))
R2 = json.load(open(os.path.join(HERE, 'round2_prompts.json'), encoding='utf-8'))
R = {}
s = P['seeker_bt_atk']
a = s.index('Make every motion'); b = s.index(' He moves like') if ' He moves like' in s else s.index(' She moves like')
look = s[s.index('An athletic'):s.index(' Wind-up')]
R['seeker_bt_atk'] = ' '.join(['2D game character attack animation, full body, front view.', look,
    'Wind-up, the first half second: smoothly and without hurry she bends her knees a little and shifts her weight onto her front leg while she raises the silver pistol in a slow continuous arc to shoulder height, aiming it out to her side with a straight arm, the gold idol held close to her chest. '
    'Release: she fires three quick shots one after another, the pistol kicking up a little with each shot and her arm settling back between them, her knees bending a little deeper and her hips twisting slightly with each recoil; with each shot only a thin puff of gray smoke rolls out of the muzzle and thins out, the gun never lights up with a flash. '
    'Recovery, the rest of the clip: she lowers the pistol in a slow smooth arc, straightens her knees gradually, raises the idol again and settles into exactly the same pose as the first frame; every move flows into the next without any sudden jumps.',
    s[b:].strip().replace('no floor, no shadow, no dust', 'no floor, no shadow, no dust')])
s = R2['liquidator_bt_hyp']
a = s.index('Wind-up,'); b = s.index(' He moves like')
R['liquidator_bt_hyp'] = s[:a] + ('Wind-up, the first second: he holds the minigun low at his right hip with his right hand, keeps his chest and face toward the viewer and with his left hand pulls a round grenade from the bandolier across his chest. '
    'Release: facing the viewer, he lobs the grenade overhand forward and up, straight over his head toward the top of the picture, and it flies out of the top of the picture; at once he pulls a second grenade and lobs it the same way, forward and up over his head; his knees bend with each throw but his hips, chest and face stay square to the viewer and he never turns to the side. '
    'Recovery, the rest of the clip: he brings his left hand back to the minigun and settles into exactly the same pose as the first frame.') + s[b:]
# seeker_bt_atk retake 1: take 1 has orange muzzle flashes on the first and third shots that light her body
R['seeker_bt_atk#2'] = R['seeker_bt_atk'].replace('with each shot only a thin puff of gray smoke rolls out of the muzzle and thins out, the gun never lights up with a flash.',
    'the shots are silent blanks: with each shot only a thin wisp of gray smoke curls out of the muzzle and thins out; the muzzle stays dark and her body and face are never lit.')
assert R['seeker_bt_atk#2'] != R['seeker_bt_atk']
# liquidator_bt_hyp retake 1: take 1 still turns three-quarter to screen-left and looks down-left after each throw (sheet 9-11, 15-18)
s = R['liquidator_bt_hyp']
a = s.index('Release:'); b = s.index('Recovery,')
R['liquidator_bt_hyp#2'] = s[:a] + ('Release: he looks up and tosses the grenade straight up over his head with a short quick flick of his left forearm, like tossing a ball up, without swinging his shoulder back, and it flies out of the top of the picture; '
    'at once he pulls a second grenade and tosses it straight up the same way; his knees bend with each toss while his hips, chest and face stay square to the viewer the whole time. ') + s[b:]
# liquidator_bt_hyp retake 2: retake 1 stays square to the viewer but tosses only one grenade
s = R['liquidator_bt_hyp#2']
a = s.index('Release:'); b = s.index('Recovery,')
R['liquidator_bt_hyp#3'] = s[:a] + ('Release: he looks up and tosses the first grenade straight up over his head with a short quick flick of his left forearm, like tossing a ball up, and it flies out of the top of the picture; '
    'then his left hand goes back to the bandolier, pulls a second round grenade and tosses it straight up over his head in the same way, so two grenades fly up one after the other; '
    'his knees bend with each toss while his hips, chest and face stay square to the viewer the whole time. ') + s[b:]
json.dump(R, open(os.path.join(HERE, 'round2b_prompts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(R), 'prompts')
