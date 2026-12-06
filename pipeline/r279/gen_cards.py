# gen_cards.py: shot cards of the twelve genre heroes (task 279), BT only -> cards/heroes/<id>.md
# Ideas follow the skills of the game's work/tasks/279-genre-heroes-ingame/design.md; prompts: prompts.json / retakes*_prompts.json.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.dirname(os.path.dirname(HERE))
ROOM = {  # canvas.py --mode measure on the tight picture, % of the figure height (stored 212)
 'beast': (10.9, 10.9), 'catthief': (7.7, 7.6), 'circe': (9.0, 9.0), 'cleopatra': (9.7, 9.7), 'cyborg': (7.1, 7.1), 'heartqueen': (12.7, 12.7),
 'hippolyta': (10.5, 10.5), 'joan': (10.2, 10.2), 'liquidator': (8.9, 8.9), 'mulan': (9.8, 9.9), 'redhood': (9.6, 9.5), 'seeker': (9.2, 9.2)}
C = {
 'cleopatra': {
  'atk': ('ranged', 'the cobra on the staff bites: venom-green light on its fangs', 'cobra head on the staff', 'steps forward, bends the front knee'),
  'sup': ('buff', 'strikes the staff on the ground, royal gesture; gold ring on the cobra head, crown and collar shine', 'cobra head (gold signs to allies, kneel mark on the strongest enemy)', 'sinks and rises'),
  'hyp': ('buff', 'pharaoh pose with the staff, a gold sun disc forms at her chest (symbol in the clip)', 'sun disc at the chest (gold shields fly to every ally)', 'deep knee bend, rises with a push')},
 'joan': {
  'atk': ('melee', 'two-handed diagonal sword cut, pale gold light along the edge', 'blade tip', 'step forward, front knee bends, hips twist'),
  'sup': ('buff', 'kneels, drives the sword point into the ground, the blade lights white-gold (the banner of the skill is her sword)', 'blade centre (light to allies)', 'kneels and rises'),
  'hyp': ('ranged', 'low wind-up, mighty cut with a gold blade (the game draws the beam of light on every enemy)', 'blade tip', 'knees bend, lunge')},
 'seeker': {
  'atk': ('ranged', 'crouch and two blank pistol shots, gun smoke only (the game draws the shots)', 'muzzle', 'crouch'),
  'sup': ('ranged', 'kneels with the gold idol, its eyes blaze amber, ring of amber light (the game raises stone spikes under the enemies)', 'idol', 'kneels and rises'),
  'hyp': ('ranged', 'deep crouch, one shot up into the vault, the idol flares (the game drops the stones)', 'muzzle', 'deep crouch, springs up')},
 'cyborg': {
  'atk': ('ranged', 'three blank shots at the viewer, recoil, gun smoke', 'muzzle', 'knees bend, weight to the front leg'),
  'sup': ('ranged', 'red scan line on the visor, one heavy aimed shot (the game draws the shots and the light cuffs)', 'muzzle', 'firm crouch'),
  'hyp': ('ranged', 'kneels, blue hexagon pattern on the chest plates, rises and fires twice (the game draws the shields and shots)', 'muzzle', 'kneels and rises')},
 'redhood': {
  'atk': ('ranged', 'hatchet chop with a green flare on the wolf head (the art has a hatchet, not the crossbow of the skill text; the game throws the projectile)', 'wolf head on the blade', 'step forward, hips twist'),
  'sup': ('ranged', 'crouch, the wolf head on the blade glows green, a green paw print on the blade (mark)', 'wolf head on the blade', 'crouch'),
  'hyp': ('melee-like summon', 'crouch and whistle, rising heavy chop with green light (the game sends the wolf)', 'blade', 'deep crouch, rises')},
 'hippolyta': {
  'atk': ('melee', 'two-handed axe chop from the shoulders, bronze light on the edge', 'axe blade', 'step forward, front knee bends'),
  'sup': ('buff (self)', 'wide stance behind the shield, the lion belt and the shield rim flare bronze', 'shield centre', 'wide knee bend'),
  'hyp': ('melee', 'battle cry with the axe raised to head height, mighty chop', 'axe blade', 'deep crouch, rises')},
 'liquidator': {
  'atk': ('ranged', 'minigun spins and fires a short volley at the viewer (blank: smoke and small sparks)', 'barrel tips', 'knees bend, weight forward'),
  'sup': ('ranged', 'red eye flares, barrels spin up, long volley in four recoils', 'barrel tips', 'low crouch'),
  'hyp': ('self', 'roars; red seams of hot metal over his skin, the steel half of his face and eye blaze red (the steel skeleton of the skill)', 'chest', 'crouch, rises')},
 'mulan': {
  'atk': ('melee', 'three quick sword strikes with an ember-red streak', 'blade tip', 'step forward, knees bend with each strike'),
  'sup': ('self', 'crouch, snaps the war fan open in front of her chest like a shield, its ribs flare ember-red', 'fan', 'low crouch'),
  'hyp': ('melee', 'very low crouch, long sweeping slash with an ember-red trail (the game runs her through the enemy line)', 'blade', 'very low crouch, lunge')},
 'heartqueen': {
  'atk': ('ranged', 'points the heart sceptre, crimson fire on the ruby heart (the game throws the fire heart)', 'ruby heart', 'knees bend, body upright'),
  'sup': ('buff', 'snaps her fingers, a fan of heart playing cards appears, glows and dissolves (the game places the card guards)', 'card fan in her hand', 'knees bend'),
  'hyp': ('ranged', 'raises the sceptre like an executioner\'s axe and chops it down, crimson trail', 'ruby heart', 'sinks, chops')},
 'circe': {
  'atk': ('ranged', 'flicks the goblet, a splash of violet potion turns to sparkles (the game throws the splash)', 'goblet rim', 'step forward'),
  'sup': ('ranged', 'circles the wand, a violet swirl at its tip (the game turns the enemy into a pig)', 'wand tip', 'weight onto one hip, knees bend'),
  'hyp': ('aoe', 'wand touches the goblet, a violet ribbon curls above it', 'goblet', 'deep bend, rises')},
 'catthief': {
  'atk': ('melee', 'claw slash with plum streaks (the art has no whip: claws instead of the whip of the skill text)', 'claw tips', 'step forward, hips twist'),
  'sup': ('self', 'crouch, the stolen necklace glows plum and gold, she clutches it', 'gem', 'crouch'),
  'hyp': ('melee', 'crouch, flurry of claw slashes with both hands, the claws glow plum', 'claw tips', 'low crouch, hips twist')},
 'beast': {
  'atk': ('melee', 'lunging diagonal slash with the wrist blades, teal light', 'blade tips', 'lunge'),
  'sup': ('melee', 'predator crouch, three fast stabs with the wrist blades', 'blade tips', 'low crouch, rises'),
  'hyp': ('melee', 'crosses the blades before the helmet, armour lines blaze teal, rises and cuts wide', 'blade tips', 'deep crouch, rises')},
}
IDLE = 'weight from leg to leg, breathing, the weapon low, cloth and hair follow'
J = json.load(open(os.path.join(HERE, 'kling_tasks_0612.json'), encoding='utf-8'))['jobs']
os.makedirs(os.path.join(LAB, 'cards', 'heroes'), exist_ok=True)
for h, slots in C.items():
    L = [f'# {h} - shot cards (task 279, Битва титанов style only)', '',
         'Owner decisions 06.12.2026: all twelve shot without waiting for his look per hero; he judges on the TEST server; BT only (Titan Idols is not ported).',
         f'Input picture: tight, built from the master art of the game task 277/278 (`tools/tight.py` defaults); room left {ROOM[h][0]} %, right {ROOM[h][1]} %, head 7.9 % in the video, 3.8 % storable at 212 px.', '']
    for sl in ('idle', 'atk', 'sup', 'hyp'):
        takes = [j for j in J if j['clip'] == f'{h}_bt_{sl}']
        tk = ' · '.join(f"{j['note'] or 'take'} {j['id'][:10]}…" + (f" ({j['result']})" if j.get('result') else '') for j in takes)
        L.append(f'clip: {h}_bt_{sl}')
        L.append('status: new (published on the stand, waits for his look on TEST)')
        if sl == 'idle':
            L += ['type: idle', f'idea: {IDLE}', 'legs: weight shift from leg to leg']
        else:
            t, idea, wf, legs = slots[sl]
            L += [f'type: {t}', f'idea: {idea}', f'wf: {wf}', f'legs: {legs}']
        L += [f'takes: {tk}', 'prompt: pipeline/r279/prompts.json (retakes: retakes1_prompts.json, retakes2_prompts.json, retakes3_prompts.json)', 'remarks: none yet', '']
    open(os.path.join(LAB, 'cards', 'heroes', h + '.md'), 'w', encoding='utf-8').write('\n'.join(L))
print('cards written')
