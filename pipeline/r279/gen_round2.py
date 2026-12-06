# gen_round2.py: round 2 of task 279 (Maxim on TEST, 07.12.2026: «пересними ролики») -> round2_prompts.json
# Ten clips, new ideas named by Maxim / the coordinator; grammar of the skill section 7 (gen_prompts.py tail and looks).
import json, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g1', os.path.join(HERE, 'gen_prompts.py'))
P = json.load(open(os.path.join(HERE, 'prompts.json'), encoding='utf-8'))


def look(clip):   # the look sentence of take 1 (between the opener and the story)
    s = P[clip]
    a = s.index('front view.') + len('front view.')
    if s[a:].lstrip().startswith('Make every motion'):
        a = s.index('phone screen.') + len('phone screen.')
    b = min(i for i in (s.find(' Idle, slow'), s.find(' Wind-up')) if i > 0)
    return s[a:b].strip()


def tail(clip):
    s = P[clip]
    i = s.find(' She moves like'); i = i if i > 0 else s.find(' He moves like')
    return s[i:].strip()


OPEN_SKILL = '2D game character skill animation, full body, front view.'
OPEN_IDLE = '2D game character idle loop animation, full body, front view.'
R = {}
R['cleopatra_bt_idle'] = ' '.join([OPEN_IDLE, look('cleopatra_bt_idle'),
    'Idle, slow and alive for the whole clip: she stands tall and slowly shifts her whole weight from one leg to the other and back, her hips swaying gently from side to side, one knee softening a little and then the other while her legs stay almost straight; her chest rises and falls with calm breathing, her free hand rests on her hip, the cobra head on her staff sways gently, the cape and the pleats of the gown sway; the staff stays planted on the ground beside her foot, and ends exactly in the pose of the first frame. She keeps standing upright the whole time and never crouches.',
    tail('cleopatra_bt_idle')])
R['circe_bt_idle'] = ' '.join([OPEN_IDLE, look('circe_bt_idle'),
    'Idle, slow and alive for the whole clip: she stands tall and slowly shifts her whole weight from one leg to the other and back, her hips swaying from side to side and her shoulders following, her legs staying almost straight; her chest rises and falls with calm breathing, she lifts the goblet a little toward her lips and lowers it again, the violet gem of the wand glints softly, her long curls and the gown sway, and ends exactly in the pose of the first frame. She keeps standing upright the whole time and never crouches.',
    tail('circe_bt_idle')])
R['seeker_bt_sup'] = ' '.join([OPEN_SKILL, look('seeker_bt_sup'),
    'Wind-up, the first second: she shifts her weight onto her front leg, bends her knees smoothly and slowly raises the gold idol high in front of her face with her left hand, the pistol held low and still at her side. Release: the eyes of the idol flare bright amber and two narrow beams of amber light shoot straight up out of the eyes of the idol and leave through the top of the picture; she leans back a little, holding the idol steady, and the beams fade. Recovery, the rest of the clip: she slowly lowers the idol to its place, straightens her knees and settles into exactly the same pose as the first frame. The light comes only from the eyes of the idol; she does not fire the pistol.',
    tail('seeker_bt_sup')])
R['seeker_bt_hyp'] = ' '.join([OPEN_SKILL, look('seeker_bt_hyp'),
    'Wind-up, the first second: she smoothly bends her knees, shifts her weight onto her back leg and brings the pistol up beside her shoulder, pointing it diagonally upward with a bent elbow, her other hand with the idol held close to her chest. Release: she fires four quick shots upward one after another, the gun kicking with each recoil and her shoulders absorbing it; with each shot only a thin puff of gray smoke rolls out of the muzzle and thins out, the gun never lights up with a flash. Recovery, the rest of the clip: she braces, slowly lowers the pistol, straightens up smoothly and settles into exactly the same pose as the first frame.',
    tail('seeker_bt_hyp').replace('no floor, no shadow, no smoke, no dust', 'no floor, no shadow, no dust')])
R['cyborg_bt_sup'] = ' '.join([OPEN_SKILL, look('cyborg_bt_sup'),
    'Wind-up, the first second: he bends his knees, shifts his weight onto one leg and with his free left hand pulls a compact black shotgun out of a hidden compartment that opens in the armour of his left thigh, his pistol held low in his right hand. Release: he levels the short shotgun toward the viewer with one hand and fires one heavy shot; the gun kicks up hard and only a thin puff of gray smoke rolls out of the muzzle and thins out, the gun never lights up with a flash. Recovery, the rest of the clip: he slides the shotgun back into his thigh armour, the compartment closes, he straightens up and settles into exactly the same pose as the first frame.',
    tail('cyborg_bt_sup').replace('His whole body and the pistol stay', 'His whole body, the pistol and the shotgun stay').replace('no floor, no shadow, no smoke, no dust', 'no floor, no shadow, no dust')])
R['cyborg_bt_hyp'] = ' '.join([OPEN_SKILL, look('cyborg_bt_hyp'),
    'Wind-up, the first second: he plants his feet wide, bends his knees and lowers his helmet a little, and a thin red light line lights up across his dark visor and grows brighter. Release: a thin straight red laser beam shoots from the visor toward the viewer and sweeps once from one side to the other as he turns his helmet, his knees bending and his shoulders turning with the sweep; then the laser switches off and the visor dims. Recovery, the rest of the clip: he straightens up, the pistol still low in his hand, and settles into exactly the same pose as the first frame. The laser is thin and red; his body is not lit by it.',
    tail('cyborg_bt_hyp')])
R['redhood_bt_hyp'] = ' '.join([OPEN_SKILL, look('redhood_bt_hyp'),
    'Wind-up, the first second: she steps her front foot forward, bends her knees and swings the hatchet back over her shoulder, twisting her hips. Release: she throws the hatchet overhand straight up and forward; it spins away out of the top of the picture with a short green streak on its blade; she stays in a low ready stance, her free hand raised, and a moment later the spinning hatchet falls back into the picture and she catches it by the handle. Recovery, the rest of the clip: she lowers the hatchet to her side, puts her free hand back on her hip and settles into exactly the same pose as the first frame.',
    tail('redhood_bt_hyp').replace('Her whole body, the hatchet and the cape stay inside the frame at all times.', 'Her whole body and the cape stay inside the frame at all times; only the thrown hatchet leaves the picture for a moment.')])
R['liquidator_bt_sup'] = ' '.join([OPEN_SKILL, look('liquidator_bt_sup'),
    'Wind-up, the first second: he plants his feet wide, sinks into a steady crouch and slowly raises the minigun to his shoulder, aiming carefully along it; a small red laser sight on top of the gun switches on and a thin red aiming beam points straight toward the viewer while he holds still for a heartbeat. Release: he fires one short heavy volley, the barrels spinning and the gun pushing his shoulders back three times; only thin puffs of gray smoke roll out of the barrels and thin out, the gun never lights up with a flash. Recovery, the rest of the clip: the laser sight switches off, the barrels slow down, he lowers the minigun to his hips, rises and settles into exactly the same pose as the first frame.',
    tail('liquidator_bt_sup').replace('no floor, no shadow, no smoke, no dust', 'no floor, no shadow, no dust')])
R['liquidator_bt_hyp'] = ' '.join([OPEN_SKILL, look('liquidator_bt_hyp'),
    'Wind-up, the first second: he holds the minigun low with his right hand, shifts his weight onto his back leg and with his left hand pulls a round grenade from the bandolier across his chest. Release: he steps forward and lobs the grenade overhand in a high arc out of the top of the picture, then quickly pulls a second grenade and lobs it the same way, his knees bending and his shoulders turning with each throw. Recovery, the rest of the clip: he brings his left hand back to the minigun, steps back and settles into exactly the same pose as the first frame.',
    tail('liquidator_bt_hyp').replace('His whole body and the minigun stay inside the frame at all times.', 'His whole body and the minigun stay inside the frame at all times; only the thrown grenades leave the picture.')])
R['beast_bt_hyp'] = ' '.join([OPEN_SKILL, look('beast_bt_hyp'),
    'Wind-up, the first second: he plants his feet, bends his knees and hunches his shoulders, and a compact silver rocket launcher with teal lights unfolds from the armour plate on his left shoulder and points upward. Release: the launcher fires three small teal rockets one after another, each leaving a short teal trail as it flies up out of the top of the picture; his body rocks back a little with each launch. Recovery, the rest of the clip: the launcher folds back into the shoulder armour, he straightens up, the wrist blades low, and settles into exactly the same pose as the first frame.',
    tail('beast_bt_hyp').replace('His whole body and the wrist blades stay inside the frame at all times.', 'His whole body and the wrist blades stay inside the frame at all times; only the small rockets leave the picture.')])
json.dump(R, open(os.path.join(HERE, 'round2_prompts.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(R), 'prompts')
