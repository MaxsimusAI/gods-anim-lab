# stand_patch.py: registers the twelve genre heroes of task 279 on the stand (sim-core.js + fx2-stand.js), idempotent.
# Stand-only approximation of the skills of design.md (game task 279): the real skill code is written in the game by
# another agent. The stand needs them only to play the new sheets in a fight and to measure the sheet timing
# (tools/art/kling/stand-survey.py of the game). Effects are the generic FX2 path of the stand (NEWSTYLE + a small SIG).
import os, re, sys
LAB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIM = os.path.join(LAB, 'assets', 'sim-core.js'); FX = os.path.join(LAB, 'assets', 'fx2-stand.js')
MARK = '/* task 279: genre heroes */'

SPECS = r"""
    /* task 279: genre heroes */
    { id: 'cleopatra', name: 'Клеопатра', el: 'light', role: 'oracle', pause: 6.2, title: 'Царица Нила', rcBt: 'buff|shield',
      cr: { name: 'Сфинкс', el: 'light', desc: 'Лев с царским платком немес и спокойным человеческим лицом.' },
      sup: { name: 'Царский указ', fx: 'buff' }, hyp: { name: 'Золото Египта', fx: 'invuln' },
      fxPlan: { atk: { kind: 'cobra_bite', color: '#7dff6b', accent: '#ffd86b', desc: 'Кобра на посохе кусает: зелёный яд с клыков.' },
                sup: { kind: 'royal_decree', color: '#ffd86b', accent: '#ffffff', desc: 'Золотое кольцо на посохе, отряд усилен, сильнейший враг на коленях.' },
                hyp: { kind: 'gold_shields', color: '#ffd86b', accent: '#fff3b0', desc: 'Золотой солнечный диск у груди, золотые щиты всем союзникам.' } } },
    { id: 'joan', name: 'Жанна', el: 'light', role: 'warrior', pause: 9.2, title: 'Орлеанская дева', rcBt: 'shield|dmg',
      cr: { name: 'Боевой конь в латах', el: 'light', desc: 'Белый конь в серебряной броне.' },
      sup: { name: 'Знамя', fx: 'buff' }, hyp: { name: 'Глас небес', fx: 'smite' },
      fxPlan: { atk: { kind: 'holy_cut', color: '#ffe9a8', accent: '#ffffff', desc: 'Удар мечом с золотым светом по клинку.' },
                sup: { kind: 'banner', color: '#ffe9a8', accent: '#6ea8ff', desc: 'Меч в землю, клинок светится, отряд защищён.' },
                hyp: { kind: 'heaven_beam', color: '#fff3b0', accent: '#ffffff', desc: 'Луч света с неба по каждому врагу.' } } },
    { id: 'seeker', name: 'Искательница', el: 'light', role: 'ranger', pause: 6.6, title: 'Охотница за реликвиями', rcBt: 'dmg|ctl',
      cr: { name: 'Каменный шакал', el: 'light', desc: 'Шакал из песчаника с золотыми вставками.' },
      sup: { name: 'Ловушка гробницы', fx: 'aoe' }, hyp: { name: 'Обвал', fx: 'annihilate' },
      fxPlan: { atk: { kind: 'pistol_double', color: '#ffc46b', accent: '#ffffff', desc: 'Два выстрела из пистолета.' },
                sup: { kind: 'idol_trap', color: '#ffb347', accent: '#fff0c0', desc: 'Глаза идола вспыхивают, каменные шипы под врагами.' },
                hyp: { kind: 'rockfall', color: '#ffb347', accent: '#c9a27a', desc: 'Выстрел в свод, камни падают на врагов.' } } },
    { id: 'cyborg', name: 'Киборг', el: 'light', role: 'ranger', pause: 6.6, title: 'Страж закона', rcBt: 'dmg|shield',
      cr: { name: 'Механический доберман', el: 'light', desc: 'Чёрный бронированный пёс-робот с красным визором.' },
      sup: { name: 'Задержание', fx: 'strike' }, hyp: { name: 'Директива', fx: 'aoe' },
      fxPlan: { atk: { kind: 'burst3', color: '#ff5a4d', accent: '#ffffff', desc: 'Три выстрела из тяжёлого пистолета.' },
                sup: { kind: 'arrest', color: '#ff3b3b', accent: '#7fd8ff', desc: 'Красный скан визора, тяжёлый выстрел, наручники света.' },
                hyp: { kind: 'directive', color: '#5ab8ff', accent: '#ffffff', desc: 'Синие шестигранные щиты союзникам, по два выстрела в каждого врага.' } } },
    { id: 'redhood', name: 'Красная Шапочка', el: 'earth', role: 'ranger', pause: 6.6, title: 'Охотница на волков', rcBt: 'dmg|ctl',
      cr: { name: 'Серый волк', el: 'earth', desc: 'Огромный серый волк с красной лентой на шее.' },
      sup: { name: 'Волчий след', fx: 'curse' }, hyp: { name: 'Серый волк', fx: 'smite' },
      fxPlan: { atk: { kind: 'hatchet_throw', color: '#6bff7a', accent: '#d8ffe0', desc: 'Бросок топорика: зелёная вспышка на волчьей голове лезвия.' },
                sup: { kind: 'wolf_mark', color: '#6bff7a', accent: '#ffffff', desc: 'Волчий след на лезвии, метка на враге.' },
                hyp: { kind: 'grey_wolf', color: '#6bff7a', accent: '#b0b0b0', desc: 'Свист, волк бросается на слабого врага.' } } },
    { id: 'hippolyta', name: 'Ипполита', el: 'earth', role: 'warrior', pause: 9.2, title: 'Царица амазонок', rcBt: 'shield|dmg',
      cr: { name: 'Кобылица Диомеда', el: 'earth', desc: 'Дикая чёрная кобылица с огненными глазами.' },
      sup: { name: 'Пояс Ипполиты', fx: 'buff' }, hyp: { name: 'Клич амазонок', fx: 'rage' },
      fxPlan: { atk: { kind: 'axe_cleave', color: '#e0a040', accent: '#fff0c0', desc: 'Удар двойной секирой по цели и соседу.' },
                sup: { kind: 'belt_shield', color: '#e0a040', accent: '#ffffff', desc: 'Пояс и щит вспыхивают бронзой, щит с отражением.' },
                hyp: { kind: 'war_cry', color: '#e0a040', accent: '#ff7a33', desc: 'Боевой клич, прыжок в гущу врагов.' } } },
    { id: 'liquidator', name: 'Ликвидатор', el: 'earth', role: 'warrior', pause: 9.2, title: 'Машина из будущего', rcBt: 'dmg|shield',
      cr: { name: 'Стальной носорог', el: 'earth', desc: 'Тяжёлый носорог-машина с хромированным рогом.' },
      sup: { name: 'Цель захвачена', fx: 'multi' }, hyp: { name: 'Перезапуск', fx: 'invuln' },
      fxPlan: { atk: { kind: 'minigun', color: '#ffb36b', accent: '#ffffff', desc: 'Очередь из пулемёта по цели и соседу.' },
                sup: { kind: 'lock_on', color: '#ff3b3b', accent: '#ffb36b', desc: 'Красный глаз, четыре очереди по слабой цели.' },
                hyp: { kind: 'steel_skeleton', color: '#ff3b3b', accent: '#c0c0c0', desc: 'Кожа в красных швах, стальной скелет.' } } },
    { id: 'mulan', name: 'Мулан', el: 'fire', role: 'rogue', pause: 5.6, title: 'Дочь, ставшая воином', rcBt: 'dmg|time',
      cr: { name: 'Огненная тигрица', el: 'fire', desc: 'Тигрица с тлеющими полосами.' },
      sup: { name: 'Веер', fx: 'buff' }, hyp: { name: 'Двенадцать лет войны', fx: 'annihilate' },
      fxPlan: { atk: { kind: 'three_cuts', color: '#ff5a3a', accent: '#ffd0a0', desc: 'Три быстрых удара мечом.' },
                sup: { kind: 'fan_parry', color: '#ff5a3a', accent: '#ffffff', desc: 'Стальной веер раскрыт как щит.' },
                hyp: { kind: 'war_run', color: '#ff5a3a', accent: '#ffb347', desc: 'Пробег сквозь строй врагов, огонь.' } } },
    { id: 'heartqueen', name: 'Королева Червей', el: 'fire', role: 'mage', pause: 7.2, title: 'Владычица карточного королевства', rcBt: 'dmg|shield',
      cr: { name: 'Карточный стражник', el: 'fire', desc: 'Огромный солдат-карта с червонной мастью и алебардой.' },
      sup: { name: 'Карточная стража', fx: 'aoe' }, hyp: { name: 'Голову с плеч!', fx: 'execute' },
      fxPlan: { atk: { kind: 'fire_heart', color: '#ff2d4b', accent: '#ffb0b0', desc: 'Огненное сердце из скипетра.' },
                sup: { kind: 'card_guards', color: '#ff2d4b', accent: '#ffffff', desc: 'Веер карт, карточная стража перед отрядом.' },
                hyp: { kind: 'off_with_head', color: '#ff2d4b', accent: '#ffd86b', desc: 'Удар скипетром как топором палача по слабому врагу.' } } },
    { id: 'circe', name: 'Цирцея', el: 'dark', role: 'hexer', pause: 6.2, title: 'Колдунья острова Ээя', rcBt: 'curse|heal',
      cr: { name: 'Сцилла', el: 'dark', desc: 'Морское чудовище с шестью собачьими головами.' },
      sup: { name: 'Превращение', fx: 'freeze' }, hyp: { name: 'Остров Ээя', fx: 'curse' },
      fxPlan: { atk: { kind: 'potion', color: '#c060ff', accent: '#f0c0ff', desc: 'Всплеск фиолетового зелья из кубка.' },
                sup: { kind: 'pig_curse', color: '#c060ff', accent: '#ff9ad8', desc: 'Вихрь на жезле, враг превращён в свинью.' },
                hyp: { kind: 'aeaea', color: '#c060ff', accent: '#7dffb0', desc: 'Лента света над кубком, враги слабеют, отряд лечится.' } } },
    { id: 'catthief', name: 'Кошка', el: 'dark', role: 'rogue', pause: 5.6, title: 'Ночная воровка', rcBt: 'dmg|shield',
      cr: { name: 'Кот-ворюга', el: 'dark', desc: 'Огромный рыжий кот с воровской маской.' },
      sup: { name: 'Кража', fx: 'strike' }, hyp: { name: 'Девять жизней', fx: 'multi' },
      fxPlan: { atk: { kind: 'claw', color: '#d05aff', accent: '#ffd0ff', desc: 'Удар когтями.' },
                sup: { kind: 'steal', color: '#d05aff', accent: '#ffd86b', desc: 'Камень ожерелья вспыхивает, щит врага у неё.' },
                hyp: { kind: 'nine_lives', color: '#d05aff', accent: '#ffffff', desc: 'Девять молниеносных ударов.' } } },
    { id: 'beast', name: 'Зверь', el: 'dark', role: 'rogue', pause: 5.6, title: 'Охотник со звёзд', rcBt: 'dmg|time',
      cr: { name: 'Ящер-ищейка', el: 'dark', desc: 'Поджарый ящер с металлической маской.' },
      sup: { name: 'Прыжок охотника', fx: 'multi' }, hyp: { name: 'Смертельная охота', fx: 'execute' },
      fxPlan: { atk: { kind: 'wrist_blades', color: '#3fe8d8', accent: '#ffffff', desc: 'Удар клинками на запястье.' },
                sup: { kind: 'hunter_leap', color: '#3fe8d8', accent: '#ffffff', desc: 'Прыжок на дальнего врага, три удара.' },
                hyp: { kind: 'death_hunt', color: '#3fe8d8', accent: '#a060ff', desc: 'Удары из тени по трём сильнейшим.' } } },
"""

SK = r"""
  /* task 279: genre heroes - stand-only skill approximations of work/tasks/279-genre-heroes-ingame/design.md (start values) */
  SK.cleopatra = {
    a: { onHit(c, t) { if (t.alive && c.roll(0.08)) c.dot(t, 0.3, 'poison', 5); }, d: f => `С шансом ${f.ch(0.08)} отравляет цель.` },
    s: { fx: 'buff', v: { x: 0.1, t: 8, st: 2 }, pick: PK.allies, run(c) { const v = this.v; for (const a of c.allies()) c.buff(a, v.x, v.t); const s = c.strong(); if (s) c.ctl(s, 'stun', v.st); },
         d: (v, f) => `Отряд +${f.x(v.x)} к атаке на ${f.t(v.t)}, сильнейший враг оглушён на ${f.t(v.st)}.` },
    h: { fx: 'invuln', v: { sh: 0.1 }, pick: PK.allies, run(c) { for (const a of c.allies()) c.shield(a, this.v.sh); }, d: (v, f) => `Каждому союзнику щит на ${f.p(v.sh)} здоровья.` },
  };
  SK.joan = {
    a: { onHit(c, t) { if (c.roll(0.08)) { const w = c.weakAlly(); if (w) c.heal(w, 1); } }, d: f => `С шансом ${f.ch(0.08)} лечит самого раненого союзника.` },
    s: { fx: 'buff', v: { sh: 0.1 }, pick: PK.allies, run(c) { for (const a of c.allies()) c.shield(a, this.v.sh); }, d: (v, f) => `Знамя: отряд получает щит ${f.p(v.sh)}.` },
    h: { fx: 'smite', v: { k: 2.5 }, pick: PK.row, run(c) { c.hits(c.L, this.v.k); }, d: (v, f) => `Луч света: ${f.k(v.k)} урона каждому врагу.` },
  };
  SK.seeker = {
    a: {},
    s: { fx: 'aoe', v: { k: 1.6 }, pick: PK.row, run(c) { c.hits(c.L, this.v.k); }, d: (v, f) => `Шипы: ${f.k(v.k)} урона каждому врагу.` },
    h: { fx: 'annihilate', v: { k: 2.2, st: 1.5 }, pick: PK.row, run(c) { const v = this.v; c.hits(c.L, v.k); for (const t of c.L) if (t.alive) c.ctl(t, 'stun', v.st); }, d: (v, f) => `Обвал: ${f.k(v.k)} урона и оглушение ${f.t(v.st)}.` },
  };
  SK.cyborg = {
    a: {},
    s: { fx: 'strike', v: { k: 1, st: 2 }, pick: PK.strong, run(c) { const v = this.v; if (!c.t) return; series(c, [c.t, c.t, c.t], v.k, 0.12); c.ctl(c.t, 'stun', v.st); }, d: (v, f) => `Три выстрела по ${f.k(v.k)} и арест на ${f.t(v.st)}.` },
    h: { fx: 'aoe', v: { sh: 0.15, k: 1.6 }, pick: PK.row, run(c) { const v = this.v; for (const a of c.allies()) c.shield(a, v.sh); c.hits(c.L, v.k); }, d: (v, f) => `Щиты ${f.p(v.sh)} союзникам, ${f.k(v.k)} урона каждому врагу.` },
  };
  SK.redhood = {
    a: {},
    s: { fx: 'curse', v: { x: 0.1, t: 8 }, pick: PK.strong, run(c) { if (c.t) c.st(c.t, 'vuln', this.v.x, this.v.t); }, d: (v, f) => `Метка: враг ${f.t(v.t)} получает на ${f.s(v.x)} больше урона.` },
    h: { fx: 'smite', v: { k: 3, st: 2 }, pick: PK.weak, run(c) { const v = this.v; if (!c.t) return; c.hit(c.t, v.k); if (c.t.alive) c.ctl(c.t, 'stun', v.st); }, d: (v, f) => `Волк: ${f.k(v.k)} урона и оглушение ${f.t(v.st)}.` },
  };
  SK.hippolyta = {
    a: {},
    s: { fx: 'buff', v: { sh: 0.15 }, pick: PK.self, run(c) { c.shield(c.u, this.v.sh); }, d: (v, f) => `Пояс: щит ${f.p(v.sh)} здоровья.` },
    h: { fx: 'rage', v: { x: 0.15, t: 6, k: 1.8 }, pick: PK.row, run(c) { const v = this.v; for (const a of c.allies()) c.buff(a, v.x, v.t); c.hits(c.L, v.k); }, d: (v, f) => `Клич: отряд +${f.x(v.x)} к атаке, ${f.k(v.k)} урона каждому врагу.` },
  };
  SK.liquidator = {
    a: {},
    s: { fx: 'multi', v: { k: 1 }, pick: PK.weak, run(c) { if (c.t) series(c, [c.t, c.t, c.t, c.t], this.v.k, 0.15); }, d: (v, f) => `Четыре очереди по ${f.k(v.k)}.` },
    h: { fx: 'invuln', v: { pct: 0.2, sh: 0.3 }, pick: PK.self, run(c) { c.healP(c.u, this.v.pct); c.shield(c.u, this.v.sh); }, d: (v, f) => `Лечит себя на ${f.p(v.pct)}, щит ${f.p(v.sh)}.` },
  };
  SK.mulan = {
    a: {},
    s: { fx: 'buff', v: { sh: 0.12 }, pick: PK.self, run(c) { c.shield(c.u, this.v.sh); }, d: (v, f) => `Веер: щит ${f.p(v.sh)}.` },
    h: { fx: 'annihilate', v: { k: 1.8 }, pick: PK.row, run(c) { const v = this.v; c.hits(c.L, v.k); for (const t of c.L) if (t.alive) c.dot(t, 0.2, 'burn', 4); }, d: (v, f) => `${f.k(v.k)} урона каждому врагу и горение.` },
  };
  SK.heartqueen = {
    a: { onHit(c, t) { if (t.alive && c.roll(0.08)) c.dot(t, 0.3, 'burn', 4); }, d: f => `С шансом ${f.ch(0.08)} поджигает цель.` },
    s: { fx: 'aoe', v: { sh: 0.1, k: 1.2 }, pick: PK.row, run(c) { const v = this.v; for (const a of c.allies()) c.shield(a, v.sh); c.hits(c.L.slice(0, 2), v.k); }, d: (v, f) => `Стража: щит ${f.p(v.sh)}, два удара по ${f.k(v.k)}.` },
    h: { fx: 'execute', v: { k: 4 }, pick: PK.weak, run(c) { if (c.t) c.hit(c.t, this.v.k); }, d: (v, f) => `${f.k(v.k)} урона самому слабому врагу.` },
  };
  SK.circe = {
    a: { onHit(c, t) { if (t.alive) c.dot(t, 0.3, 'poison', 5); }, d: f => `Отравляет цель на ${f.t(5)}.` },
    s: { fx: 'freeze', v: { st: 2.5 }, pick: PK.strong, run(c) { if (c.t) c.ctl(c.t, 'stun', this.v.st); }, d: (v, f) => `Превращает врага в свинью на ${f.t(v.st)}.` },
    h: { fx: 'curse', v: { x: 0.2, t: 4, k: 0.5 }, pick: PK.row, run(c) { const v = this.v; for (const t of c.L) c.curse(t, v.x, v.t); for (const a of c.allies()) c.heal(a, v.k); }, d: (v, f) => `Враги слабее на ${f.x(v.x)}, отряд лечится.` },
  };
  SK.catthief = {
    a: {},
    s: { fx: 'strike', v: { k: 1, sh: 0.12 }, pick: PK.strong, run(c) { if (c.t) c.hit(c.t, this.v.k); c.shield(c.u, this.v.sh); }, d: (v, f) => `Крадёт щит: ${f.p(v.sh)}.` },
    h: { fx: 'multi', v: { k: 0.4 }, pick: PK.randRep(9), run(c) { series(c, c.L, this.v.k, 0.08); }, d: (v, f) => `Девять ударов по ${f.k(v.k)}.` },
  };
  SK.beast = {
    a: {},
    s: { fx: 'multi', v: { k: 1 }, pick: PK.weak, run(c) { if (c.t) series(c, [c.t, c.t, c.t], this.v.k, 0.12); }, d: (v, f) => `Три удара клинками по ${f.k(v.k)}.` },
    h: { fx: 'execute', v: { k: 2 }, pick: PK.rand(3), run(c) { c.hits(c.L, this.v.k); }, d: (v, f) => `${f.k(v.k)} урона трём врагам.` },
  };
"""

WEAP = r"""
    /* task 279 */ cleopatra: { w: 'staff' }, joan: { w: 'sword' }, seeker: { w: 'img' }, cyborg: { w: 'img' }, redhood: { w: 'axe' }, hippolyta: { w: 'axe' },
    liquidator: { w: 'img' }, mulan: { w: 'sword' }, heartqueen: { w: 'staff' }, circe: { w: 'staff' }, catthief: { w: 'claw' }, beast: { w: 'claw' },"""
FXS = r"""
    /* task 279 */ cleopatra: { c: '#ffd86b', head: 'orb' }, joan: { c: '#ffe9a8', head: 'orb' }, seeker: { c: '#ffc46b', head: 'orb' }, cyborg: { c: '#ff5a4d', head: 'orb' },
    redhood: { c: '#6bff7a', head: 'orb' }, hippolyta: { c: '#e0a040', head: 'orb' }, liquidator: { c: '#ffb36b', head: 'orb' }, mulan: { c: '#ff5a3a', head: 'flame' },
    heartqueen: { c: '#ff2d4b', head: 'flame' }, circe: { c: '#c060ff', head: 'wisp' }, catthief: { c: '#d05aff', head: 'wisp' }, beast: { c: '#3fe8d8', head: 'shard' },"""

FX2 = r"""
/* task 279: genre heroes on the stand - generic FX2 path (NEWSTYLE + small SIG); the game draws its own effects */
(() => {
  const H = {
    cleopatra: ['light', 'oracle', 'staff', false, '#ffd86b', { a: 'hex', s: 'buff', h: 'invuln' }],
    joan: ['light', 'warrior', 'sword', true, '#ffe9a8', { a: 'melee', s: 'buff', h: 'smite' }],
    seeker: ['light', 'ranger', 'gun', false, '#ffc46b', { a: 'shot', s: 'aoe', h: 'annihilate' }],
    cyborg: ['light', 'ranger', 'gun', false, '#ff5a4d', { a: 'shot', s: 'strike', h: 'aoe' }],
    redhood: ['earth', 'ranger', 'axe', false, '#6bff7a', { a: 'shot', s: 'curse', h: 'smite' }],
    hippolyta: ['earth', 'warrior', 'axe', true, '#e0a040', { a: 'melee', s: 'buff', h: 'rage' }],
    liquidator: ['earth', 'warrior', 'gun', false, '#ffb36b', { a: 'shot', s: 'multi', h: 'invuln' }],
    mulan: ['fire', 'rogue', 'sword', true, '#ff5a3a', { a: 'melee', s: 'buff', h: 'annihilate' }],
    heartqueen: ['fire', 'mage', 'staff', false, '#ff2d4b', { a: 'shot', s: 'aoe', h: 'execute' }],
    circe: ['dark', 'hexer', 'staff', false, '#c060ff', { a: 'hex', s: 'freeze', h: 'curse' }],
    catthief: ['dark', 'rogue', 'claw', true, '#d05aff', { a: 'melee', s: 'strike', h: 'multi' }],
    beast: ['dark', 'rogue', 'claw', true, '#3fe8d8', { a: 'melee', s: 'multi', h: 'execute' }],
  };
  for (const id in H) {
    const [el, role, weapon, melee, col, sp] = H[id];
    SPEC[id] = { a: { fx: sp.a }, s: { fx: sp.s }, h: { fx: sp.h } };
    NEWSTYLE[id] = { el, role, weapon, melee, proj: melee ? 'orb' : 'orb', col };
    const a = melee ? {
      col, core: '#ffffff',
      lunge(F, e) {
        F.st.playAnim(e.u, 'atk', REL_MELEE);
        F.atkGlowNew(e.u);
        const fly = Math.max(.08, T_MELEE - REL_MELEE);
        F.at(F.relDt('atk', REL_MELEE), () => F.slashWave(F.wp('a'), F.tc(e.tgt, .45), fly, { col, core: '#ffffff', R: 22 }));
      },
    } : { col, cast: shootA({ col, trail: col, flashR: 10 }) };
    SIG[id] = { motif: 'sparks', a, s: { col, blessCol: col, shieldCol: col }, h: { col, skyCol: '#0a0610', shieldCol: col, blessCol: col } };
  }
  // the minigun shoots from his place (warrior in the sim, ranged in the clip)
  BR.NOLEAP_NEW.add('liquidator');
})();
"""


def patch(path, edits):
    s = open(path, encoding='utf-8').read()
    if MARK in s or 'task 279: genre heroes' in s:
        print(os.path.basename(path), 'already patched'); return
    for anchor, text, where in edits:
        n = s.count(anchor)
        if n != 1: sys.exit(f'{os.path.basename(path)}: anchor found {n} times: {anchor[:60]!r}')
        i = s.index(anchor)
        s = s[:i + len(anchor)] + text + s[i + len(anchor):] if where == 'after' else s[:i] + text + s[i:]
    open(path, 'w', encoding='utf-8', newline='').write(s)
    print(os.path.basename(path), 'patched')


patch(SIM, [
    ('  const NEW_SPECS = [\n', SPECS, 'after'),
    ("  for (const sp of NEW_SPECS) {\n    SUPERS[sp.id].desc = skDesc(sp.id, 's');", SK + '\n', 'before'),
    ("  Object.assign(WEAPONS, {\n    perun: { w: 'axe' },", WEAP, 'after'),
    ("  Object.assign(FXS, {\n    perun: { c: '#ffd86b', head: 'orb' },", FXS, 'after'),
])
patch(FX, [("/* === 10 BESPOKE TURNKEY GODS FOR FX2 («КУЗНИЦА») === */", FX2, 'before')])
