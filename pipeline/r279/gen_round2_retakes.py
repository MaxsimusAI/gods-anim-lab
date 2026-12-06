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
# liquidator_bt_sup take 1: on the shot a big orange fireball flash covers his whole body for a frame (against the prompt)
s = R2['liquidator_bt_sup']
a = s.index('Release:'); b = s.index('Recovery,')
R['liquidator_bt_sup'] = s[:a] + ('Release: the laser sight switches off and he fires one short heavy volley, the barrels spinning and the gun pushing his shoulders back three times; '
    'only small thin puffs of gray smoke roll out of the barrels and thin out; there is no fire, no flash and no explosion at the muzzle, the gun and his body never light up. ') + s[b:].replace('Recovery, the rest of the clip: the laser sight switches off, the barrels slow down,', 'Recovery, the rest of the clip: the barrels slow down,')
WHY['liquidator_bt_sup'] = 'take 1: a big orange fireball flash covers his whole body on the shot frame'
# cyborg_bt_sup take 1: the black shotgun points straight at the viewer, so it is foreshortened and lost against his black armour; a fire flash at his face on the shot
s = R2['cyborg_bt_sup']
a = s.index('Wind-up,'); b = s.index(' He moves like')
R['cyborg_bt_sup'] = s[:a] + ('Wind-up, the first second: he bends his knees, shifts his weight onto one leg and with his free left hand pulls a compact shotgun with a bright silver barrel and a silver pump out of a hidden compartment that opens in the armour of his left thigh, his pistol held low in his right hand. '
    'Release: he holds the shotgun at hip height with one hand, its whole length clearly visible against his body, aimed forward and a little to the side, and fires one heavy shot; the gun kicks back toward his shoulder and only a thin puff of gray smoke rolls out of the muzzle and thins out; there is no fire and no flash, the gun and his body never light up. '
    'Recovery, the rest of the clip: he slides the shotgun back into his thigh armour, the compartment closes, he straightens up and settles into exactly the same pose as the first frame.') + s[b:]
WHY['cyborg_bt_sup'] = 'take 1: black shotgun aimed at the viewer is foreshortened and lost against the black armour; a fire flash at his face on the shot'
# liquidator_bt_sup retake 2 (retake 1 = 'liquidator_bt_sup'): in retake 1 the laser sight points down to the floor, and two big orange flashes light his body
s = R2['liquidator_bt_sup']
a = s.index('Wind-up,'); b = s.index(' He moves like')
R['liquidator_bt_sup#2'] = s[:a] + ('Wind-up, the first second: he plants his feet wide, sinks into a steady crouch and raises the minigun to chest height, aiming it forward and a little to the right side of the picture; '
    'a small red laser sight on top of the gun switches on and a thin straight red aiming beam shines from the gun level across the picture to the right edge, clearly visible, while he holds still for a heartbeat. '
    'Release: he fires one short heavy volley, the barrels spinning and the gun pushing his shoulders back three times; only a small thin puff of gray smoke rolls out of the barrels and thins out; the gun never lights up with a flash and his body is never lit. '
    'Recovery, the rest of the clip: the laser sight switches off, the barrels slow down, he lowers the minigun to his hips, rises and settles into exactly the same pose as the first frame.') + s[b:]
WHY['liquidator_bt_sup#2'] = 'retake 1: the laser sight points down to the floor; two big orange flashes light his body'
json.dump(R, open(os.path.join(HERE, 'round2_retakes_prompts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump(WHY, open(os.path.join(HERE, 'round2_retakes_why.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(R), 'retakes')
