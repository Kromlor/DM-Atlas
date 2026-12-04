#!/usr/bin/env python3
"""Build "The Stolen Midwinter Star" (Christmas one-shot, D&D club Dec 2026).

Writes:
  campaigns/the-stolen-midwinter-star.dmatlas.json   (re-importable campaign file)
  src/data/midwinter.js                              (bundled into index.html by tools/build.py)

All content is original or SRD 5.2.1 (CC-BY-4.0). Same input gives byte-identical output.
"""
import json, os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CID = 'the-stolen-midwinter-star'
GENERATED = '2026-12-04T00:00:00Z'
SIZES = ['4 players', '5–6 players', '7–8 players', '9–10 players']

def e(s): return H.escape(s, quote=False)
def ra(text): return f'<blockquote class="readaloud">{e(text)}</blockquote>'
def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def table(cols, rows):
    return ('<table><thead><tr>' + ''.join(f'<th>{e(c)}</th>' for c in cols) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')
def callout(s, cls='callout'): return f'<div class="{cls}">{s}</div>'

# ---------------------------------------------------------------- foes
def F(count, stat, label=None, note=None):
    d = {'count': count, 'name': label or stat}
    if label and label != stat: d['stat'] = stat; d['label'] = label
    if note: d['note'] = note
    return d

def enc(size, enemies, difficulty, tactics, foes):
    return {'enemies': f'{size}: {enemies}', 'difficulty': difficulty, 'tactics': tactics, 'foes': foes}

MITTEN = lambda: F(1, 'Goblin Boss', 'Big Mitten', 'Flees or talks once half the gang is down.')
SNOWG = lambda n: F(n, 'Goblin Warrior', 'Snow Goblin', 'Snowballs use the Shortbow attack.')
SNOWJAW = lambda: F(1, 'Winter Wolf', 'Old Snowjaw')

# ---------------------------------------------------------------- bestiary
def abil(mods, saves=None):
    names = ['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA']; saves = saves or {}
    fm = lambda m: ('+' if m >= 0 else '−') + str(abs(m))
    return [[n, str(10 + 2 * m), fm(m), fm(saves.get(n, m))] for n, m in zip(names, mods)]

def beast(id, name, meta, ac, hp, hpDice, init, speed, mods, lines, sections, desc, res='', vul='', imm='', saves=None):
    return {'id': id, 'name': name, 'meta': meta, 'audience': 'dm', 'ac': ac, 'init': init, 'hp': hp, 'hpDice': hpDice,
            'speed': speed, 'abilities': abil(mods, saves), 'lines': lines, 'res': res, 'vul': vul, 'imm': imm,
            'sections': sections, 'description': desc}

def sec(title, *entries): return {'title': title, 'entries': [{'name': n, 'text': t} for n, t in entries]}

RIME_TRAITS = [
    ('Lonely Heart', 'Once the party’s Warmth reaches half the Warmth target (round up), Rime has Disadvantage on attack rolls. When Warmth reaches the target, she stops fighting and her minions melt (see Scene 5).'),
]
RIME_ACTIONS = sec('Actions',
    ('Multiattack', 'Rime makes two Frost Shard attacks.'),
    ('Frost Shard', 'Melee or Ranged Attack Roll: +5, reach 5 ft. or range 60 ft. Hit: 9 (2d6 + 2) Cold damage, and the target’s Speed decreases by 10 feet until the start of Rime’s next turn.'),
    ('Blizzard Burst (Recharge 5–6)', 'Constitution Saving Throw: DC 13, each creature in a 15-foot-radius Sphere centered on a point Rime can see within 90 feet. Failure: 13 (3d8) Cold damage. Success: Half damage. The area is Difficult Terrain until the end of Rime’s next turn.'))
RIME_BONUS = sec('Bonus Actions', ('Blizzard Step (3/Day)', 'Rime teleports up to 30 feet to an unoccupied space she can see.'))
RIME_REACT = sec('Reactions', ('Frost Ward (2/Day)', 'Trigger: Rime is hit by an attack roll. Response: Rime gains +3 AC against that attack, possibly causing it to miss. She loses this Reaction once the Star orb is broken.'))
RIME_LINES = ['Saving Throws Int +5, Wis +3', 'Skills Arcana +5, Insight +3', 'Immunities Cold', 'Senses Passive Perception 11', 'Languages Common, Sylvan', 'CR 4 (XP 1,100; PB +2)']
RIME_MODS = [-1, 2, 1, 3, 1, 2]

BESTIARY = [
    beast('gingerbread-brute', 'Gingerbread Brute', 'Medium Construct, Unaligned', 12, 22, '4d8 + 4', '+0', '30 ft.', [2, 0, 1, -4, -1, -2],
          ['Immunities Poison; Poisoned', 'Senses Passive Perception 9', 'Languages None', 'CR 1/2 (XP 100; PB +2)'],
          [sec('Traits', ('Soggy', 'If a creature douses the brute with water or cocoa (an action, within 5 feet or thrown up to 20 feet), the brute’s Speed is halved and it has Disadvantage on attack rolls until the end of its next turn.')),
           sec('Actions', ('Frosting Slam', 'Melee Attack Roll: +4, reach 5 ft. Hit: 7 (1d10 + 2) Bludgeoning damage.'),
               ('Gumdrop Hurl', 'Ranged Attack Roll: +4, range 30/60 ft. Hit: 5 (1d6 + 2) Bludgeoning damage.'))],
          'A prize-winning gingerbread house brought to life by Rime’s frost magic as a diversion. It crumbles once the Star is gone or after 3 rounds.', imm='Poison'),
    beast('clockwork-nutcracker-soldier', 'Clockwork Nutcracker Soldier', 'Medium Construct, Unaligned', 16, 26, '4d8 + 8', '+1', '30 ft.', [2, 1, 2, -4, 0, -5],
          ['Immunities Poison, Psychic; Charmed, Exhaustion, Frightened, Poisoned', 'Senses Darkvision 60 ft.; Passive Perception 10', 'Languages None', 'CR 1 (XP 200; PB +2)'],
          [sec('Traits', ('Wind-Up Key', 'A creature within 5 feet can take an action to turn the key backward with a DC 13 Dexterity (Sleight of Hand) or Strength (Athletics) check. On a success, the soldier has the Incapacitated condition until the end of its next turn.')),
           sec('Actions', ('Multiattack', 'The soldier makes two Bayonet attacks.'),
               ('Bayonet', 'Melee Attack Roll: +4, reach 5 ft. Hit: 6 (1d8 + 2) Piercing damage.'))],
          'Toy soldiers built by old Master Pellwick, woken by his daughter to guard the Star’s trail.', imm='Poison, Psychic'),
    beast('nutcracker-general', 'Nutcracker General', 'Medium Construct, Unaligned', 17, 52, '8d8 + 16', '+1', '30 ft.', [3, 1, 2, -1, 1, 0],
          ['Immunities Poison, Psychic; Charmed, Exhaustion, Frightened, Poisoned', 'Senses Darkvision 60 ft.; Passive Perception 11', 'Languages understands Common but can’t speak', 'CR 3 (XP 700; PB +2)'],
          [sec('Traits', ('Wind-Up Key', 'As the soldier’s trait, but the DC is 15.')),
           sec('Actions', ('Multiattack', 'The general makes two Saber attacks.'),
               ('Saber', 'Melee Attack Roll: +5, reach 5 ft. Hit: 8 (1d10 + 3) Slashing damage.')),
           sec('Bonus Actions', ('Drumroll', 'One Clockwork Nutcracker Soldier within 30 feet that can hear the general takes a Reaction to make one Bayonet attack.'))],
          'Only at tables of 5 or more players.', imm='Poison, Psychic'),
    beast('bumble-frostback-yeti', 'Bumble, Frostback Yeti', 'Large Monstrosity, Neutral', 13, 51, '6d10 + 18', '+1', '40 ft., Climb 40 ft.', [4, 1, 3, -2, 1, -2],
          ['Skills Perception +3, Stealth +3', 'Immunities Cold', 'Senses Darkvision 60 ft.; Passive Perception 13', 'Languages understands Common but can’t speak', 'CR 3 (XP 700; PB +2)'],
          [sec('Traits', ('Snow Camouflage', 'Bumble has Advantage on Dexterity (Stealth) checks made in snow.'),
                ('Hurting Paw', 'A goblin’s spear tip is stuck in Bumble’s paw. Calm him (DC 13 Wisdom (Animal Handling); Advantage with food, cocoa or peppermints) and pull it out (DC 12 Wisdom (Medicine) or Strength (Athletics)) and he becomes a friend.')),
           sec('Actions', ('Multiattack', 'Bumble makes two Claw attacks.'),
               ('Claw', 'Melee Attack Roll: +6, reach 5 ft. Hit: 9 (1d10 + 4) Slashing damage.'),
               ('Chilling Roar (Recharge 6)', 'Wisdom Saving Throw: DC 12, each creature in a 30-foot Emanation originating from Bumble. Failure: The target has the Frightened condition until the end of its next turn.'))],
          'Rime’s only friend. Hurting, not evil.', imm='Cold'),
    beast('snowman-sentinel', 'Snowman Sentinel', 'Medium Construct, Unaligned', 11, 19, '3d8 + 6', '−1', '20 ft.', [2, -1, 2, -4, 0, -3],
          ['Vulnerabilities Fire', 'Immunities Cold, Poison; Poisoned', 'Senses Darkvision 60 ft.; Passive Perception 10', 'Languages None', 'CR 1/2 (XP 100; PB +2)'],
          [sec('Actions', ('Snow Fist', 'Melee Attack Roll: +4, reach 5 ft. Hit: 6 (1d8 + 2) Bludgeoning damage.'),
               ('Hurl Snowball', 'Ranged Attack Roll: +4, range 30/60 ft. Hit: 5 (1d6 + 2) Cold damage, and the target’s Speed decreases by 10 feet until the start of its next turn.'))],
          'Coal-eyed snowmen. They melt into slush the moment Rime gives up.', vul='Fire', imm='Cold, Poison'),
    beast('grand-snowman', 'Grand Snowman', 'Large Construct, Unaligned', 12, 68, '8d10 + 24', '−1', '30 ft.', [4, -1, 3, -4, 0, -3],
          ['Vulnerabilities Fire', 'Immunities Cold, Poison; Poisoned', 'Senses Darkvision 60 ft.; Passive Perception 10', 'Languages None', 'CR 3 (XP 700; PB +2)'],
          [sec('Actions', ('Multiattack', 'The snowman makes two Slam attacks.'),
               ('Slam', 'Melee Attack Roll: +6, reach 5 ft. Hit: 11 (2d6 + 4) Bludgeoning damage.'),
               ('Avalanche Belly (Recharge 5–6)', 'Dexterity Saving Throw: DC 13, each creature in a 15-foot Cone. Failure: 14 (4d6) Cold damage, and the target has the Prone condition. Success: Half damage only.'))],
          'Only at tables of 9–10 players.', vul='Fire', imm='Cold, Poison'),
    beast('mistress-rime', 'Mistress Rime', 'Medium Humanoid (Wizard), Neutral', 15, 66, '12d8 + 12', '+2', '30 ft.', RIME_MODS, RIME_LINES,
          [sec('Traits', *RIME_TRAITS), RIME_ACTIONS, RIME_BONUS, RIME_REACT],
          'Rosie Pellwick, the toymaker’s daughter. She wants to be wanted, not to hurt anyone. At 0 HP she is knocked out, never killed.', imm='Cold', saves={'INT': 5, 'WIS': 3}),
    beast('mistress-rime-big-table', 'Mistress Rime (9–10 players)', 'Medium Humanoid (Wizard), Neutral', 15, 99, '18d8 + 18', '+2', '30 ft.', RIME_MODS, RIME_LINES,
          [sec('Traits', *RIME_TRAITS, ('Wintry Echo', 'Rime takes a second turn on initiative count 10 each round.')), RIME_ACTIONS, RIME_BONUS, RIME_REACT],
          'Big-table version: more HP and a second turn. Use this block at 9–10 players.', imm='Cold', saves={'INT': 5, 'WIS': 3}),
]

# ---------------------------------------------------------------- pregens
def W(ref, **kw):
    w = {'ref': ref, 'grip': 'one', 'ability': 'auto', 'profOverride': 'auto', 'atkExtra': 0, 'dmgExtra': 0, 'extraNote': ''}
    w.update(kw); return w

def custom(name, damage, dtype, atk, dmg, note, kind='Melee', base='quarterstaff'):
    return W(base, name=name, damage=damage, damageType=dtype, kind=kind, profOverride='yes', atkExtra=atk, dmgExtra=dmg, extraNote=note)

HEROES = [
    dict(n=1, name='Bramble Ironmitten', tag='dwarf toymaker', species='Dwarf', cls='Fighter (Champion)', ac=19, hp=34, speed='30 ft', init=1, pp=13,
         mods=[3, 1, 3, 0, 1, -1], simple=True, martial=True,
         weapons=[W('warhammer'), W('handaxe')],
         feats=['Second Wind (2 uses): Bonus Action, regain 1d10 + 3 HP.', 'Action Surge (1 use per rest): take one extra action.',
                'Improved Critical: scores a critical hit on a 19 or 20.', 'Defense fighting style (already in AC). Weapon Mastery: Warhammer (Push), Handaxe (Vex).',
                'Dwarf: Darkvision 120 ft., Resistance to Poison damage, Dwarven Toughness.'],
         look='Stout, soot-smudged apron, a toymaker’s hammer that doubles as a weapon.', saveDc='', spellAtk=''),
    dict(n=2, name='Brother Tannen Lumen', tag='lantern priest', species='Human', cls='Cleric (Light Domain)', ac=18, hp=24, speed='30 ft', init=0, pp=13,
         mods=[2, 0, 2, 0, 3, 1], simple=True, martial=True, weapons=[W('mace')], saveDc=13, spellAtk=5,
         feats=['Cantrips: Sacred Flame (DC 13 Dex save, 1d8 Radiant), Guidance, Light.', 'Spell slots: 4 × 1st, 2 × 2nd. Prepared: Bless, Cure Wounds, Healing Word, Shield of Faith, Aid, Spiritual Weapon; always: Burning Hands, Faerie Fire, Scorching Ray, See Invisibility.',
                'Channel Divinity (2 uses): Radiance of the Dawn — each enemy within 30 ft. makes a Con save, 2d10 + 3 Radiant (half on success); or Divine Spark.',
                'Warding Flare (3 uses): Reaction, give an attacker Disadvantage.', 'Divine Order: Protector (heavy armor, martial weapons). Human: Resourceful (Heroic Inspiration after each Long Rest).'],
         look='Tall and calm, carries a brass lantern that never goes out.'),
    dict(n=3, name='Sprig Tinseltoe', tag='gift-wrapping burglar', species='Halfling', cls='Rogue (Thief)', ac=14, hp=24, speed='30 ft', init=3, pp=13,
         mods=[-1, 3, 2, 1, 1, 0], simple=True, martial=False, profW=['shortsword'], weapons=[W('shortsword'), W('shortbow')],
         feats=['Sneak Attack +2d6 once per turn (Advantage, or an ally next to the target).', 'Cunning Action: Dash, Disengage or Hide as a Bonus Action. Steady Aim.',
                'Fast Hands and Second-Story Work (climbing costs no extra movement).', 'Expertise: Stealth +7, Sleight of Hand +7. Thieves’ Tools.',
                'Halfling: Luck (reroll a natural 1), Brave, Nimbleness.'],
         look='Tiny, quick fingers, pockets full of ribbon and stolen bows.', saveDc='', spellAtk=''),
    dict(n=4, name='Pip Gingersnap', tag='cocoa-powered wizard', species='Forest Gnome', cls='Wizard (Evoker)', ac=12, hp=20, speed='30 ft', init=2, pp=11,
         mods=[-1, 2, 2, 3, 1, 0], simple=True, martial=False, weapons=[W('dagger')], saveDc=13, spellAtk=5,
         feats=['Cantrips: Fire Bolt (+5, 1d10 Fire), Mage Hand, Light, Minor Illusion.', 'Spell slots: 4 × 1st, 2 × 2nd. Prepared: Mage Armor (AC 15), Magic Missile, Shield, Burning Hands, Scorching Ray, Misty Step.',
                'Potent Cantrip: a target that saves against or dodges your damaging cantrip still takes half damage.', 'Gnome: Darkvision 60 ft., Gnomish Cunning (Advantage on Int, Wis and Cha saves), Speak with Animals.'],
         look='Wild ginger hair, steaming mug always in hand, scorched mittens.'),
    dict(n=5, name='Rook Yule-Hauler', tag='log-carrying brawler', species='Orc', cls='Barbarian (Path of the Berserker)', ac=15, hp=35, speed='30 ft', init=2, pp=13,
         mods=[3, 2, 3, -1, 1, 0], simple=True, martial=True, weapons=[W('greataxe'), W('handaxe')],
         feats=['Rage (3 uses): +2 damage on Strength attacks, Resistance to Bludgeoning, Piercing and Slashing.', 'Reckless Attack. Danger Sense. Frenzy: first Reckless hit while raging adds 2d6.',
                'Unarmored Defense (in AC). Weapon Mastery: Greataxe (Cleave), Handaxe (Vex).', 'Orc: Darkvision 120 ft., Relentless Endurance (drop to 1 HP instead of 0, once per Long Rest), Adrenaline Rush.'],
         look='Huge, cheerful, carries the village Yule log on one shoulder.', saveDc='', spellAtk=''),
    dict(n=6, name='Carol Bellweather', tag='the caroling bard', species='Human', cls='Bard (College of Lore)', ac=13, hp=24, speed='30 ft', init=2, pp=12,
         mods=[-1, 2, 2, 0, 1, 3], simple=True, martial=False, weapons=[W('dagger'), W('light-crossbow')], saveDc=13, spellAtk=5,
         feats=['Cantrips: Vicious Mockery (DC 13 Wis save, 1d6 Psychic and Disadvantage on its next attack), Light.', 'Spell slots: 4 × 1st, 2 × 2nd. Prepared: Healing Word, Dissonant Whispers, Faerie Fire, Thunderwave, Heroism, Shatter.',
                'Bardic Inspiration (3 uses, d6). Cutting Words: subtract a d6 from an enemy’s roll.', 'Jack of All Trades. Human: Resourceful (Heroic Inspiration after each Long Rest).'],
         look='Red scarf, silver hand-bells, never stops humming.'),
    dict(n=7, name='Juniper Silverscale', tag='knight of the frost', species='Silver Dragonborn', cls='Paladin (Oath of Devotion)', ac=19, hp=28, speed='30 ft', init=0, pp=10,
         mods=[3, 0, 2, -1, 0, 2], simple=True, martial=True, weapons=[W('longsword'), W('javelin')], saveDc=12, spellAtk=4,
         feats=['Frost Breath (2 uses): replaces one attack — 15-ft. Cone, DC 12 Dex save, 1d10 Cold (half on success). Resistance to Cold damage.', 'Lay on Hands: 15 HP pool.',
                'Divine Smite: after a hit, spend a slot for +2d8 Radiant. Spell slots: 3 × 1st. Prepared: Bless, Cure Wounds, Command, Heroism; always: Protection from Evil and Good, Shield of Faith.',
                'Channel Divinity (2 uses): Divine Sense or Sacred Weapon. Defense fighting style (in AC).'],
         look='Silver scales that frost over when she is angry, a shield painted with a star.'),
    dict(n=8, name='Nissa Frostwhistle', tag='sleigh-scout', species='Wood Elf', cls='Ranger (Hunter)', ac=15, hp=28, speed='35 ft', init=3, pp=14,
         mods=[0, 3, 2, 0, 2, -1], simple=True, martial=True,
         weapons=[W('longbow', atkExtra=2, extraNote='Archery fighting style'), W('scimitar')], saveDc=12, spellAtk=4,
         feats=['Hunter’s Mark (2 free casts): +1d6 Force on each hit against the marked target.', 'Colossus Slayer: +1d8 once per turn against a target that is missing HP.',
                'Spell slots: 3 × 1st. Prepared: Cure Wounds, Goodberry, Ensnaring Strike, Speak with Animals.', 'Archery fighting style (in the longbow). Weapon Mastery: Longbow (Slow), Scimitar (Nick).',
                'Elf: Darkvision 60 ft., Fey Ancestry, Keen Senses, Trance. Wood Elf speed 35 ft.'],
         look='Ice-blue cloak, a sled-whistle on a cord, eyes that miss nothing.'),
    dict(n=9, name='Hazel Pinecone', tag='keeper of the evergreen', species='Frost Goliath', cls='Druid (Circle of the Land, Polar)', ac=15, hp=24, speed='35 ft', init=2, pp=15,
         mods=[0, 2, 2, 1, 3, -1], simple=True, martial=False,
         weapons=[custom('Shillelagh Staff', '1d8', 'Force', 3, 3, 'Shillelagh: uses Wisdom, d8 Force damage')], saveDc=13, spellAtk=5,
         feats=['Cantrips: Shillelagh, Produce Flame (+5, 1d8 Fire), Ray of Frost.', 'Spell slots: 4 × 1st, 2 × 2nd. Prepared: Healing Word, Cure Wounds, Entangle, Faerie Fire, Moonbeam, Spike Growth; always: Fog Cloud, Hold Person.',
                'Wild Shape (2 uses): become a beast of CR 1/4 or lower that can’t fly (e.g. a wolf).', 'Goliath: Frost’s Chill (2 uses) — on a hit, +1d6 Cold and the target’s Speed drops 10 ft.; Powerful Build.'],
         look='Gentle giant with pine needles in her braids and a staff cut from the Great Evergreen.'),
    dict(n=10, name='Mistle Quickstep', tag='snowfall monk', species='High Elf', cls='Monk (Warrior of the Open Hand)', ac=15, hp=24, speed='40 ft', init=3, pp=14,
         mods=[0, 3, 2, 0, 2, -1], simple=True, martial=False,
         weapons=[custom('Unarmed Strike (Martial Arts)', '1d6', 'Bludgeoning', 3, 3, 'Martial Arts: Dexterity, d6'),
                  W('quarterstaff', atkExtra=3, dmgExtra=3, extraNote='Monk weapon: uses Dexterity')],
         feats=['Martial Arts: an extra Unarmed Strike as a Bonus Action.', 'Focus Points (3): Flurry of Blows, Patient Defense, Step of the Wind. Deflect Attacks.',
                'Open Hand Technique: when Flurry of Blows hits, knock the target Prone, push it 15 ft., or stop its Reactions.', 'Elf: Darkvision 60 ft., Fey Ancestry, Keen Senses, Trance; Prestidigitation.'],
         look='Barefoot even in snow, moves so lightly she leaves no footprints.', saveDc='', spellAtk=''),
]

def fmt(m): return ('+' if m >= 0 else '−') + str(abs(m))

def pc_record(h):
    return {'id': f'pc-midwinter-{h["n"]}', 'name': h['name'], 'player': '', 'cls': h['cls'], 'species': h['species'], 'level': 3,
            'ac': h['ac'], 'hp': h['hp'], 'maxHp': h['hp'], 'pp': h['pp'], 'saveDc': h.get('saveDc', ''), 'spellAtk': h.get('spellAtk', ''),
            'initBonus': h['init'], 'str': h['mods'][0], 'dex': h['mods'][1], 'profSimple': h['simple'], 'profMartial': h['martial'],
            'profWeapons': h.get('profW', []), 'conditions': [], 'concentrating': False, 'concentrationSpell': '',
            'notes': 'Pregen #%d — %s. Speed %s. %s\n• ' % (h['n'], h['tag'], h['speed'], h['look']) + '\n• '.join(h['feats']),
            'weapons': h['weapons'], 'inspiration': False, 'deathSaves': {'s': 0, 'f': 0}}

def hero_sheet(h):
    mods = ' · '.join(f'{a} {fmt(m)}' for a, m in zip(['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA'], h['mods']))
    casting = f'<p><b>Spell save DC</b> {h["saveDc"]} · <b>Spell attack</b> +{h["spellAtk"]}</p>' if h.get('saveDc') else ''
    return (f'<p class="sub">{e(h["species"])} · {e(h["cls"])} · Level 3 · Proficiency Bonus +2</p>'
            f'<p><i>{e(h["look"])}</i></p>'
            f'<p><b>AC</b> {h["ac"]} · <b>HP</b> {h["hp"]} · <b>Speed</b> {e(h["speed"])} · <b>Initiative</b> {fmt(h["init"])} · <b>Passive Perception</b> {h["pp"]}</p>'
            f'<p>{mods}</p>{casting}' + ul([e(f) for f in h['feats']]))

# ---------------------------------------------------------------- scenes
CAROL = 'Red is the hearth-fire, green is the pine, / Gold is the Star where the Midwinter shines, / Silver the snowfall, blue the long night — / Ring them in order and all will be bright.'

def scene(title, readAloud, html, encounters=None):
    return {'title': title, 'readAloud': readAloud, 'encounters': encounters or [], 'html': ''.join(ra(r) for r in readAloud) + html}

S0_RA = 'Snow has fallen on Hollyhearth for three days, soft and blue under the lanterns. Tonight is Midwinter Eve, the longest night of the year. Everyone in the village has gathered around the Great Evergreen. At its very top sits the Midwinter Star, a glowing star the size of a pumpkin. For as long as anyone can remember, its light has kept the Long Night’s deadly cold away. You’re here for cocoa, games and carols. You have no idea tonight is about to go very wrong.'
S1_THEFT = 'Mid-chorus, every lantern in the square goes out at once. Frost races across the windows in curling flower shapes. Then the prize-winning gingerbread houses groan, crack, and stand up on gumdrop legs! While everyone screams, small white-cloaked figures scramble up the Great Evergreen. A sack closes over the Midwinter Star. The square goes dark and bitterly cold.'
S2_RA = 'The forest past the village is striped red and white. Peppermint trees with curled tops stand thick in the snow. The air smells sweet and sharp. Tiny footprints and a dragged sack-trail weave between the trunks. Somewhere ahead, someone giggles, then shushes someone else.'
S3_RA = 'A crooked sign reads PELLWICK’S TOYS. Inside, everything is coated in frost. Rocking horses, dolls and wooden trains sit on shelves, all staring at the door. In the back stands a row of tall nutcracker soldiers, painted red and blue, silent and still. A heavy door with five bells hanging beside it blocks the way deeper. On the floor, a trail of glittering Star-light runs under that door.'
S4_RA = 'Past the workshop, the Star-trail climbs to a narrow bridge of blue ice stretched across a deep chasm. Halfway across sits a huge furry white shape, rocking and moaning. It lifts one massive paw. A jagged black shard is stuck deep in it. The creature sees you and lets out a roar that shakes snow off the cliffs.'
S5_RA = 'The palace is carved from one enormous glacier. Inside, every wall shows your reflection. On a throne of ice sits a woman in a gown of falling snow, with frost in her silver hair. Beside her, the Midwinter Star glows inside an orb of ice. Snowmen with coal eyes turn their heads toward you. Her voice echoes: “Did Hollyhearth send you? Forty years, and they finally send someone. To take something back.”'
END_TALK = 'Rime carries the Star down the mountain herself, with Bumble padding beside her. When it settles back on the Great Evergreen, the cold breaks like an egg. Old Bettina is the first to hug her. The Mayor, red-faced, adds one name to the guest list in big letters: ROSIE PELLWICK. That morning it snows again, but this time it’s soft and sparkly, and everyone laughs.'
END_FIGHT = 'You carry the Star home as the sky turns pink. The village cheers. Later, someone notices a figure in a snowy gown watching from the ridge. Bettina walks out alone with two mugs of cocoa. She doesn’t come back for a long time. When she does, there are two sets of footprints.'

def big(s): return f'<p class="callout"><b>Big table:</b> {s}</p>'
def cut(s): return f'<p><b>If you’re behind:</b> {s}</p>'

SESSIONS = [
    {'id': 'scene-0', 'number': '0', 'title': 'Pick Your Hero (15 min)', 'summary': 'Hand out pregens, a 3-minute rules refresher, then the opening read-aloud.',
     'scenes': [scene('Hand out the heroes', [], '<p>Open <b>Party → 🎁 Load pregenerated heroes</b> and load one hero per player, in order (heroes 1–4 for 4 players; add the next hero for each extra player). Each player writes their own name on the card.</p>'
                      + '<p><b>Rules refresher (3 minutes):</b></p>' + ul(['<b>To try something hard,</b> roll a d20, add the number next to the skill, and tell the DM the total.', '<b>On your turn,</b> you can move, take one action, and sometimes take a Bonus Action.', '<b>The DM’s question is always “What do you do?”</b> Any idea is allowed. The dice decide how it goes.'])
                      + cut('pre-assign heroes before the kids sit down.')),
                scene('Opening', [S0_RA], '')]},
    {'id': 'scene-1', 'number': '1', 'title': 'The Midwinter Festival (15 min)', 'summary': 'Festival games, plant the carol clue, then the theft and a gingerbread diversion.',
     'scenes': [scene('Festival games', [], '<p>Each player picks one game and makes one roll against <b>DC 12</b>. A success earns <b>Heroic Inspiration</b> (reroll one die later).</p>'
                      + table(['Game', 'Roll'], [['Snowball toss', 'Dexterity (Sleight of Hand) or an attack roll'], ['Cocoa-chugging contest', 'Constitution saving throw'], ['Carol contest', 'Charisma (Performance)'], ['Gingerbread-house build', 'Intelligence check (artisan’s tools allowed)'], ['Sled race', 'Strength (Athletics) or Dexterity (Acrobatics)']])),
                scene('The carol — plant the clue', [CAROL], '<p>Everyone sings “The Five Lights of Midwinter.” Read it slowly. <b>It is the answer to the Scene 3 bell puzzle</b> (red, green, gold, silver, blue).</p>'),
                scene('The theft', [S1_THEFT],
                      ul(['<b>Gingerbread Brutes (optional):</b> a diversion. They crumble once the Star is gone or after 3 rounds. Throwing cocoa or water makes one Soggy.',
                          '<b>Tibbs the lamplighter</b> (11) saw the goblins run toward the Peppermint Wood, and “a lady made of snow” on the ridge. He thinks she was crying.',
                          '<b>Old Bettina the baker</b> recognizes the frost flowers: “Only one person ever made those. Rosie Pellwick. She lived with her father in the toy workshop past the Wood. The other children laughed at her because it snowed whenever she cried. She left, and… I never stood up for her.” She hands over <b>an old festival invitation</b> addressed to Rosie that she never sent. <b>Warmth item 1.</b>',
                          '<b>Mayor Holloway Puddingstone</b> panics, then gives the party a map, a thermos of hot cocoa and 2 Potions of Healing. Rosie is not on his guest list and never has been.'])
                      + '<p><b>If you’re ahead:</b> DC 12 Wisdom (Insight) on the Mayor shows he knows exactly why Rosie left.</p>' + big('skip the gingerbread fight and spend the time on festival games.'),
                      [enc(SIZES[0], '2 Gingerbread Brutes', 'Easy warm-up (200 XP)', 'Brutes smash decorations more than heroes. They crumble after 3 rounds.', [F(2, 'Gingerbread Brute')]),
                       enc(SIZES[1], '3 Gingerbread Brutes', 'Easy warm-up (300 XP)', 'Brutes smash decorations more than heroes. They crumble after 3 rounds.', [F(3, 'Gingerbread Brute')]),
                       enc(SIZES[2], '4 Gingerbread Brutes', 'Easy warm-up (400 XP)', 'Brutes smash decorations more than heroes. They crumble after 3 rounds.', [F(4, 'Gingerbread Brute')]),
                       {'enemies': '9–10 players: no fight — run the festival games instead', 'difficulty': 'Skip', 'tactics': 'The brutes crumble as soon as the Star is taken.'}])]},
    {'id': 'scene-2', 'number': '2', 'title': 'The Peppermint Wood (20 min)', 'summary': 'Track the goblins; Big Mitten’s gang ambushes the party.',
     'scenes': [scene('Into the Wood', [S2_RA], ul(['<b>Tracking:</b> DC 12 Wisdom (Survival). Success: the party spots the ambush and the goblins don’t get surprise. Failure: the goblins attack from hiding, and the surprised characters have Disadvantage on initiative.',
                                                   '<b>Terrain:</b> peppermint trunks give Half Cover. Snowdrifts are Difficult Terrain. On the frozen pond, a creature that Dashes makes a DC 10 Dexterity save or falls Prone.'])),
                scene('Big Mitten’s ambush', [], ul(['The goblins throw snowballs (use their Shortbow attack). They flee when Big Mitten drops or half of them are down.',
                                                   '<b>Talking:</b> a bribe of sweets, or DC 13 Charisma (Intimidation or Persuasion), gets Big Mitten to talk: “The Ice Lady paid us in peppermints! She went to the old toy shop, then up to her palace past the yeti bridge. Don’t tell her we told!”',
                                                   '<b>Loot:</b> 2 Potions of Healing and a bag of peppermints (they count as sweets for goblins or yetis).']) + cut('the goblins flee as soon as Big Mitten drops.'),
                      [enc(SIZES[0], 'Big Mitten (Goblin Boss), 1 Dire Wolf, 4 Snow Goblins', 'Low (600 XP)', 'Big Mitten rides the wolf; goblins pelt the back row with snowballs.', [MITTEN(), F(1, 'Dire Wolf'), SNOWG(4)]),
                       enc(SIZES[1], 'Big Mitten, 2 Dire Wolves, 6 Snow Goblins', 'Low (900 XP)', 'Wolves pin the front line; goblins hide behind trunks.', [MITTEN(), F(2, 'Dire Wolf'), SNOWG(6)]),
                       enc(SIZES[2], 'Big Mitten, Old Snowjaw (Winter Wolf), 6 Snow Goblins', 'Low (1,200 XP)', 'Old Snowjaw opens with Cold Breath, then fights to protect Big Mitten.', [MITTEN(), SNOWJAW(), SNOWG(6)]),
                       enc(SIZES[3], 'Big Mitten, Old Snowjaw, 2 Dire Wolves, 4 Snow Goblins', 'Low (1,500 XP)', 'Run goblins and wolves as squads on one initiative each.', [MITTEN(), SNOWJAW(), F(2, 'Dire Wolf'), SNOWG(4)])])]},
    {'id': 'scene-3', 'number': '3', 'title': 'The Frozen Toy Workshop (25 min)', 'summary': 'Search Rosie’s old home, solve the five-bell lock, fight the clockwork guards.',
     'scenes': [scene('Pellwick’s Toys', [S3_RA], '<p><b>Places to search</b> (Investigation or Perception, DC 12):</p>' + ol([
                    '<b>Rosie’s little room:</b> a crayon drawing of a girl alone on a hill, looking down at a festival, labeled <i>“Me at the Festival — someday.”</i> <b>Warmth item 2.</b>',
                    '<b>The workbench:</b> brass wind-up keys and notes in her father’s handwriting — reveals the soldiers’ Wind-Up Key weakness.',
                    '<b>Stitched sampler on the wall:</b> the carol’s verse, if the party has forgotten it.'])),
                scene('The five-bell lock', [], '<p>The bells are red, green, gold, silver and blue. The answer is <b>red, green, gold, silver, blue</b>.</p>' + ul([
                    '<b>Right order:</b> the door swings open and a little music box plays the carol. Half the soldiers (round down) start the fight wound down: Incapacitated until the end of round 2. The music box is <b>Warmth item 3</b> — Rosie’s father made it for her.',
                    '<b>Wrong order:</b> the bells clang off-key. Soldiers march out at full strength and Ice Mephits pour from the chimney. Tick the Long Night clock.']) + cut('give the bell order away through the sampler.')),
                scene('The clockwork guard', [], '<p>Any character next to a soldier can take an action to turn its key backward (DC 13 Dexterity (Sleight of Hand) or Strength (Athletics)). That soldier is Incapacitated until the end of its next turn.</p>',
                      [enc(SIZES[0], '3 Clockwork Nutcracker Soldiers, 3 Ice Mephits', 'Moderate (900 XP)', 'Soldiers march in a line; mephits harass spellcasters and burst when they die.', [F(3, 'Clockwork Nutcracker Soldier'), F(3, 'Ice Mephit')]),
                       enc(SIZES[1], 'Nutcracker General, 2 Soldiers, 2 Ice Mephits', 'Moderate (1,300 XP)', 'The General uses Drumroll every turn.', [F(1, 'Nutcracker General'), F(2, 'Clockwork Nutcracker Soldier'), F(2, 'Ice Mephit')]),
                       enc(SIZES[2], 'Nutcracker General, 4 Soldiers, 3 Ice Mephits', 'Moderate (1,800 XP)', 'Soldiers act as one squad.', [F(1, 'Nutcracker General'), F(4, 'Clockwork Nutcracker Soldier'), F(3, 'Ice Mephit')]),
                       enc(SIZES[3], 'Nutcracker General, 5 Soldiers, 5 Ice Mephits', 'Moderate (2,200 XP)', 'Soldiers and mephits act as two squads.', [F(1, 'Nutcracker General'), F(5, 'Clockwork Nutcracker Soldier'), F(5, 'Ice Mephit')])])]},
    {'id': 'scene-4', 'number': '4', 'title': 'The Yeti’s Bridge (15 min)', 'summary': 'Cross a crumbling ice bridge and befriend — or fight — Bumble the yeti.',
     'scenes': [scene('The bridge', [S4_RA], ul(['<b>The bridge (60 ft):</b> each crosser makes a DC 12 Dexterity (Acrobatics) or Strength (Athletics) check. Failure: slip, take 2d6 Bludgeoning falling into a snowbank 20 ft below, and climb back with a DC 12 Strength (Athletics) check. Tick the clock once per failed crossing.'])),
                scene('Bumble', [], '<p>Bumble is Rime’s only friend. A goblin’s spear tip is stuck in his paw: he’s in pain, not evil.</p>' + ul([
                    '<b>Calm him:</b> DC 13 Wisdom (Animal Handling). Advantage when offering food, cocoa or peppermints. <i>Speak with Animals</i> also works.',
                    '<b>Remove the shard:</b> DC 12 Wisdom (Medicine) or Strength (Athletics). A failed Athletics check means Bumble swats the helper by accident (1d6 Bludgeoning).',
                    '<b>Befriended:</b> Bumble carries everyone across (no bridge checks), mimes that “the snow lady is sad,” and shows up in Scene 5 as <b>Warmth item 4</b>.']) + big('parley only — no yeti fight at 9–10 players.') + cut('skip the bridge checks if Bumble is calmed quickly.'),
                      [enc(SIZES[0], 'Bumble (only if the party attacks)', 'Low–Moderate (700 XP)', 'Bumble stops the moment someone offers food or kindness.', [F(1, 'Bumble, Frostback Yeti')]),
                       enc(SIZES[1], 'Bumble and a Polar Bear', 'Low–Moderate (1,150 XP)', 'The bear is Bumble’s friend and leaves if he calms down.', [F(1, 'Bumble, Frostback Yeti'), F(1, 'Polar Bear')]),
                       enc(SIZES[2], 'Bumble and 2 Polar Bears', 'Moderate (1,600 XP)', 'The bears leave if Bumble calms down.', [F(1, 'Bumble, Frostback Yeti'), F(2, 'Polar Bear')]),
                       {'enemies': '9–10 players: parley only', 'difficulty': 'Skip', 'tactics': 'Bumble roars once, then waits to see what the heroes do.'}])]},
    {'id': 'scene-5', 'number': '5', 'title': 'The Glacier Palace (30 min)', 'summary': 'Face Mistress Rime: fight her, or reach her with Warmth.',
     'scenes': [scene('The throne of ice', [S5_RA], '<p>Rime talks first. If the party listens, she explains that she wanted Hollyhearth to feel how cold it is to be left out, just for one night. The fight starts if anyone attacks, insults her, or grabs for the Star.</p>' + ul([
                    '<b>Falling icicles (initiative 20, losing ties):</b> one 10-ft. square (two squares at 7+ players): DC 12 Dexterity save or 2d6 Piercing.',
                    '<b>The Star orb:</b> AC 15, 20 HP. Breaking it frees the Star, and Rime loses Frost Ward for the rest of the fight.'])),
                scene('The Warmth talk-down', [], '<p>On their turn, a player can use their action to reach Rime instead of attacking. Reach the Warmth target and she stops.</p>'
                      + table(['Players', 'Warmth needed'], [['4–5', '3'], ['6–8', '4'], ['9–10', '5']])
                      + table(['Way to earn Warmth', 'Warmth'], [['Show a Warmth item: the invitation, the drawing, the music box, or Bumble arriving (each works once)', '+1, no roll'],
                                                                ['Honest, kind words: DC 13 Charisma (Persuasion or Performance) or Wisdom (Insight); DC 10 once Rime is Bloodied', '+1 on a success'],
                                                                ['A joke at her expense, a lie, or a threat', '+0, and she gains Advantage on her next attack']])
                      + '<p>When Warmth reaches the target, her minions melt into slush and she lowers her hands. If Rime drops to 0 HP she is knocked out, not killed, and the Star is freed.</p>' + cut('lower the Warmth target by 1.'),
                      [enc(SIZES[0], 'Mistress Rime, 3 Snowman Sentinels, 2 Ice Mephits', 'High (1,600 XP)', 'Rime stays back and uses Blizzard Step; snowmen guard the orb.', [F(1, 'Mistress Rime'), F(3, 'Snowman Sentinel'), F(2, 'Ice Mephit')]),
                       enc(SIZES[1], 'Rime, Sleet (Winter Wolf), 6 Snowman Sentinels', 'High (2,400 XP)', 'Sleet guards Rime; snowmen guard the orb.', [F(1, 'Mistress Rime'), F(1, 'Winter Wolf', 'Sleet'), F(6, 'Snowman Sentinel')]),
                       enc(SIZES[2], 'Rime, Sleet and a second Winter Wolf, 7 Snowman Sentinels', 'High (3,200 XP)', 'Snowmen act as one squad.', [F(1, 'Mistress Rime'), F(1, 'Winter Wolf', 'Sleet'), F(1, 'Winter Wolf', 'Frostfang'), F(7, 'Snowman Sentinel')]),
                       enc(SIZES[3], 'Rime (big-table block, Wintry Echo), 2 Winter Wolves, Grand Snowman, 8 Snowman Sentinels', 'High (4,000+ XP)', 'Rime takes a second turn on initiative 10. Lean on the Warmth path.', [F(1, 'Mistress Rime (9–10 players)', 'Mistress Rime'), F(1, 'Winter Wolf', 'Sleet'), F(1, 'Winter Wolf', 'Frostfang'), F(1, 'Grand Snowman'), F(8, 'Snowman Sentinel')])])]},
    {'id': 'scene-6', 'number': '6', 'title': 'Dawn over Hollyhearth (10 min)', 'summary': 'The ending and the Midwinter Gifts.',
     'scenes': [scene('If they talked her down', [END_TALK], ''),
                scene('If they defeated her', [END_FIGHT], ''),
                scene('If the whole party drops', [], '<p>They wake up in Hollyhearth, wrapped in blankets — Bumble carried them home. The Star is back on the tree: Rime returned it after seeing what her anger cost. She is waiting on the ridge, hoping someone will come.</p>'),
                scene('Rewards', [], '<p>Each player rolls once on the <b>Midwinter Gifts</b> table (Tables tab — use the Roll d12 button). The village gives the gifts at the feast.</p>')]},
]

# ---------------------------------------------------------------- tables, items, npcs ...
GIFTS = [
    ('Ever-Warm Mittens', 'You have Resistance to Cold damage.'),
    ('Bottomless Cocoa Mug', 'Once per Long Rest, drink it as a Bonus Action to regain 2d4 + 2 HP.'),
    ('Snow Globe of Stillness', 'Once per day, as an action, one creature within 30 ft. makes a DC 13 Wisdom save. On a failure, its Speed is 0 until the end of its next turn.'),
    ('Jingle Bell Ward', 'Once per day, ring it to set an alarm around a 30-ft. area for 8 hours, like the Alarm spell.'),
    ('Peppermint Wand', '3 charges. As an action, make a ranged spell attack (+5, 60 ft.) for 2d6 Radiant damage. Regains 1d3 charges at dawn.'),
    ('Star-Shard Pendant', 'Sheds Bright Light in a 20-ft. radius on command. Once per Long Rest, reroll a failed saving throw.'),
    ('North-Wind Sled', 'A feather-light sled that carries two riders downhill at 60 ft. per round.'),
    ('Ornament Pocket', 'A glass bauble that holds up to 1 cubic foot of stuff and weighs nothing.'),
    ('Gingerbread Helper', 'Once per day, plant this cookie and it grows into a tiny helper for 1 hour, like Unseen Servant.'),
    ('Wreath of Welcome', 'For 1 hour per day, you have Advantage on Charisma checks to make friends.'),
    ('Snowflake Cloak', 'Advantage on Dexterity (Stealth) checks in snow. Once per day, fall gently as with Feather Fall.'),
    ('Rosie’s Snowflake', 'Talk-down ending only (otherwise reroll). Once per day, cast Ray of Frost (+5, 1d8 Cold) as it snows softly around you.'),
]
EVENTS = [
    'A snow hare leads the party to a shortcut. Skip one bridge check in Scene 4.',
    'A sudden squall hits. Everyone has Disadvantage on Perception checks until the next scene.',
    'Lost carolers need help getting home. They thank the party with a bag of peppermints.',
    'A frozen peppermint tree cracks and falls. DC 12 Dexterity save or take 1d6 Bludgeoning damage.',
    'A goblin straggler begs to join the party and swears it will be good. It knows that Rime “cries snow.”',
    'An Ice Mephit prankster steals someone’s hat and dares them to chase it.',
    'A frozen lantern lies in the snow. Lighting it reveals the Star-trail, and whoever lit it gains Heroic Inspiration.',
    'Frost-flower words appear on the ice: “Go home. You never wanted me there.”',
]
SCALING_ROWS = [
    ['1. Gingerbread diversion (optional)', 'Easy', '2 Gingerbread Brutes', '3 Gingerbread Brutes', '4 Gingerbread Brutes', 'Skip — festival games'],
    ['2. Peppermint Wood ambush', 'Low', 'Big Mitten, 1 Dire Wolf, 4 Snow Goblins (600)', 'Big Mitten, 2 Dire Wolves, 6 Snow Goblins (900)', 'Big Mitten, Old Snowjaw, 6 Snow Goblins (1,200)', 'Big Mitten, Old Snowjaw, 2 Dire Wolves, 4 Snow Goblins (1,500)'],
    ['3. Frozen Toy Workshop', 'Moderate', '3 Soldiers, 3 Ice Mephits (900)', 'General, 2 Soldiers, 2 Mephits (1,300)', 'General, 4 Soldiers, 3 Mephits (1,800)', 'General, 5 Soldiers, 5 Mephits (2,200)'],
    ['4. Yeti’s Bridge (only if they fight)', 'Low–Moderate', 'Bumble (700)', 'Bumble, 1 Polar Bear (1,150)', 'Bumble, 2 Polar Bears (1,600)', 'Parley only'],
    ['5. Glacier Palace', 'High', 'Rime, 3 Snowmen, 2 Ice Mephits (1,600)', 'Rime, Sleet, 6 Snowmen (2,400)', 'Rime, 2 Winter Wolves, 7 Snowmen (3,200)', 'Rime (big-table), 2 Winter Wolves, Grand Snowman, 8 Snowmen (4,000+)'],
    ['Warmth needed', '—', '3', '4', '4', '5'],
]

OVERVIEW_HTML = (
    '<p>A 150-minute, level-3 Christmas one-shot for <b>4 to 10 players</b> with pregenerated heroes, written for the D&amp;D 2024 rules. Built for the Wildcat Gaming Guild’s Dec 18 session.</p>'
    '<p>On Midwinter Eve, someone steals the glowing Midwinter Star from the top of Hollyhearth’s Great Evergreen. Without it, the Long Night’s cold will bury the village by dawn. The trail leads through the Peppermint Wood, past an abandoned toy workshop and over the Yeti’s Bridge to the Glacier Palace of <b>Mistress Rime</b>, a lonely frost-mage who grew up in Hollyhearth and was never once invited to the festival. The party can defeat her, or talk her down and bring her home.</p>'
    + table(['#', 'Scene', 'Time', 'If you’re behind'], [['0', 'Pick your hero', '15 min', 'Pre-assign heroes'], ['1', 'The Midwinter Festival', '15 min', 'Skip the gingerbread fight'], ['2', 'The Peppermint Wood', '20 min', 'Goblins flee when the boss drops'],
                                                       ['3', 'The Frozen Toy Workshop', '25 min', 'Give the bell clue for free'], ['4', 'The Yeti’s Bridge', '15 min', 'Parley only'], ['5', 'The Glacier Palace', '30 min', 'Lower the Warmth target by 1'],
                                                       ['6', 'Dawn over Hollyhearth', '10 min', 'Read the short ending'], ['—', 'Buffer', '20 min', '—']])
    + '<p><b>Tone:</b> cozy and funny, with one lightly spooky moment (the dark workshop). At 0 HP use normal death saves; Rime wants the Star, not anyone hurt.</p>'
    + '<p><b>Running it:</b> load the heroes from <b>Party → 🎁 Load pregenerated heroes</b>. Each fight in the Scenes tab has one <b>Add to Initiative Tracker</b> button per table size — press the one that matches your table.</p>')
SCALING_HTML = ('<p>Budgets use the 2024 XP table for level 3 (Low 150, Moderate 225, High 400 per character). “Snow Goblin” is the SRD Goblin Warrior and “Big Mitten” the SRD Goblin Boss; Old Snowjaw, Sleet and Frostfang are SRD Winter Wolves.</p>'
    + table(['Encounter', 'Target', '4 players', '5–6 players', '7–8 players', '9–10 players'], SCALING_ROWS)
    + '<h4>Big-table rules (7 or more players)</h4>' + ol([
        '<b>Squad turns.</b> Monsters of the same kind share one initiative count and act together.',
        '<b>On deck.</b> When you call a player’s turn, also name who’s next. A player who hasn’t decided after about 30 seconds takes the Dodge action.',
        '<b>Kid jobs.</b> Initiative Keeper, Loot Scribe, Night-Clock Keeper and Monster Counter keep waiting players engaged.',
        '<b>Cut the optional fights.</b> At 9–10 players, skip the gingerbread and yeti fights so the boss scene gets its full 30 minutes.',
        '<b>Average damage.</b> Use the average number printed in each monster attack instead of rolling. Players still roll their own dice.']))
CLOCK_HTML = ('<p>The clock has 6 boxes. Tick one when the party takes a Short Rest, a Scene 4 bridge check fails, or the Scene 3 bells are rung in the wrong order.</p>'
              '<p>If all 6 are filled before Scene 5, the palace starts the fight in a blizzard: Rime’s minions each gain 5 Temporary Hit Points.</p>')

PRINT_BASE = 'https://kromlor.github.io/DM-Atlas/campaigns/the-stolen-midwinter-star/'
PRINT_HTML = ('<p>Everything you need on paper, ready to print on US Letter paper:</p>' + ul([
    f'<a href="{PRINT_BASE}Midwinter_Character_Sheets.pdf">Hero character sheets</a>: one page per player (11 pages).',
    f'<a href="{PRINT_BASE}Midwinter_Battle_Maps.pdf">Battle maps</a>: 5 maps, each as an overview page plus four 1-inch-grid tiles for miniatures (26 pages).',
    f'<a href="{PRINT_BASE}Midwinter_DM_Module.pdf">DM module</a>: the full adventure with stat blocks, tables, Warmth-item cut-outs and the Long Night clock.'])
    + '<p>The links need internet. On a jump drive, the same PDFs are in the <i>campaigns/the-stolen-midwinter-star</i> folder.</p>')

NPCS = [
    dict(name='Mayor Holloway Puddingstone', role='Village leader', look='Round and red-cheeked.', voice='Talks fast when he’s nervous.', wants='The Star back before anyone blames him.', secret='Rosie was never invited — that was his choice.', knows='The village map and the way to the Peppermint Wood.'),
    dict(name='Old Bettina', role='Baker, Rosie’s childhood friend', look='Floury hands, shawl, sad eyes.', voice='Slow and soft.', wants='To make things right with Rosie.', secret='She laughed along with the others long ago and has regretted it ever since.', knows='Rosie’s name, the toy workshop, the frost flowers. Carries the unsent invitation (Warmth item 1).'),
    dict(name='Tibbs', role='Lamplighter, age 11', look='Gap-toothed, too-big coat, ladder on his back.', voice='Excited; exaggerates everything.', wants='To be a hero.', secret='', knows='Goblins ran toward the Wood; a crying snow lady stood on the ridge.'),
    dict(name='Big Mitten', role='Goblin boss (SRD Goblin Boss)', look='One huge red mitten, white cloak.', voice='Squeaky and greedy.', wants='Peppermints. Lots of peppermints.', secret='He’d sell out the Ice Lady for a bag of sweets.', knows='Rime’s route: the toy shop, the yeti bridge, the palace.'),
    dict(name='Bumble', role='Frostback yeti', look='Huge and shaggy; a spear tip in one paw.', voice='Moans and grunts; understands Common.', wants='The shard out of his paw.', secret='He is Rime’s only friend.', knows='Rime is sad, not wicked.'),
    dict(name='Mistress Rime (Rosie Pellwick)', role='Villain, frost-mage', look='A gown of falling snow, silver hair, frost on her fingertips.', voice='Echoing, proud, cracks when she talks about the festival.', wants='To be wanted.', secret='She doesn’t truly want Hollyhearth to freeze. Kindness reaches her.', knows='Everything.'),
]
LOCATIONS = [
    ('Hollyhearth Square', 'The village green around the Great Evergreen: cocoa stalls, a gingerbread-house contest, a carol stage, sled run on the hill.'),
    ('The Peppermint Wood', 'Red-and-white striped trees, snowdrifts (Difficult Terrain), a frozen pond. Goblin ambush country.'),
    ('Pellwick’s Toys', 'Rosie’s childhood home and her father’s abandoned workshop: frozen toys, the five-bell door, the clockwork guard.'),
    ('The Yeti’s Bridge', 'A 60-ft. bridge of blue ice across a chasm, with a 20-ft. drop into a snowbank. Bumble sits halfway across.'),
    ('The Glacier Palace', 'Carved from one glacier; mirror-like walls, falling icicles, the throne of ice and the Star in its orb.'),
]
SECRET_HTML = ('<p><b>Mistress Rime is Rosie Pellwick</b>, the toymaker’s daughter. She left Hollyhearth 40 years ago because the other children mocked her frost magic — it snowed whenever she cried. Every Midwinter since, she has watched the festival from the ridge.</p>'
               '<p>This year she hired Big Mitten’s goblins to steal the Star so Hollyhearth would feel, for one night, how cold being left out is. She doesn’t actually want anyone to freeze. If the party treats her kindly, she gives up.</p>')
WARMTH_HTML = ol(['<b>Bettina’s unsent invitation</b> (Scene 1).', '<b>Rosie’s drawing</b>, “Me at the Festival — someday” (Scene 3).', '<b>The music box</b> that plays the carol (Scene 3, solving the bells).', '<b>Bumble</b> arriving at the palace (Scene 4, if befriended).']) + '<p>Each one gives +1 Warmth, no roll, once.</p>'

HANDBOOK_SECTIONS = [
    {'id': 'welcome', 'title': 'Welcome to Hollyhearth', 'audience': 'player', 'html': '<p>Hollyhearth is a snowy village in the hills. Every Midwinter Eve — the longest night of the year — everyone gathers around the Great Evergreen for cocoa, games and carols. At the top of the tree glows the <b>Midwinter Star</b>, whose light keeps the Long Night’s deadly cold away.</p><p>You are heroes of Hollyhearth, here for the festival. Pick one of the heroes below.</p>'},
    {'id': 'how-to-play', 'title': 'How to Play (the 3 rules)', 'audience': 'player', 'html': ol(['<b>To try something hard,</b> roll a d20, add the number next to the skill, and tell the DM the total.', '<b>On your turn,</b> you can move, take one action, and sometimes take a Bonus Action.', '<b>The DM will ask “What do you do?”</b> Any idea is allowed. The dice decide how it goes.'])},
    {'id': 'carol', 'title': 'The Five Lights of Midwinter (carol)', 'audience': 'player', 'html': f'<blockquote class="readaloud">{e(CAROL)}</blockquote>'},
] + [{'id': f'hero-{h["n"]}', 'title': f'Hero {h["n"]}: {h["name"]}', 'audience': 'player', 'html': hero_sheet(h)} for h in HEROES]

CAMPAIGN = {
    'app': 'DM Atlas', 'format': 'dm-atlas-campaign', 'version': 1, 'id': CID, 'generated': GENERATED,
    'title': 'The Stolen Midwinter Star', 'shortTitle': 'Midwinter Star', 'subtitle': 'A Christmas one-shot for 4–10 heroes · Dungeon Master’s Guide',
    'system': 'D&D 2024 rules (5.5e)', 'sessionLabel': 'Scene',
    'facts': {'Level': '3 (10 pregens)', 'Players': '4–10', 'Length': 'About 2½ hours', 'Scenes': '7', 'Rules': 'D&D 2024 (5.5e)'},
    'summary': 'Someone has stolen the Midwinter Star from Hollyhearth’s Great Evergreen. Follow the trail through the Peppermint Wood, a frozen toy workshop and the Yeti’s Bridge to the Glacier Palace — and decide whether to defeat Mistress Rime or bring her home.',
    'dmWarning': '🔒 For the Dungeon Master only. The Scenes, NPCs, Bestiary and Secrets tabs contain spoilers. Show players only the Player Handbook window.',
    'partyHint': '4–10 players, level 3 pregens',
    'overview': [{'id': 'at-a-glance', 'title': 'At a Glance', 'audience': 'dm', 'html': OVERVIEW_HTML},
                 {'id': 'scaling', 'title': 'Scaling for 4 to 10 Players', 'audience': 'dm', 'html': SCALING_HTML},
                 {'id': 'clock', 'title': 'The Long Night Clock (optional)', 'audience': 'dm', 'html': CLOCK_HTML},
                 {'id': 'print', 'title': 'Print Pack (paper copies)', 'audience': 'dm', 'html': PRINT_HTML}],
    'sessions': SESSIONS,
    'npcs': [dict(n, audience='dm') for n in NPCS],
    'locations': [{'name': n, 'html': f'<p>{e(t)}</p>', 'audience': 'dm'} for n, t in LOCATIONS],
    'locations_player': [{'name': n, 'text': t} for n, t in LOCATIONS[:1]],
    'bestiary': BESTIARY,
    'srdRefs': {'snow goblin': 'Goblin Warrior', 'big mitten': 'Goblin Boss', 'old snowjaw': 'Winter Wolf', 'sleet': 'Winter Wolf', 'frostfang': 'Winter Wolf'},
    'items': [{'id': f'gift-{i + 1}', 'name': n, 'type': 'Midwinter Gift (d12 = %d)' % (i + 1), 'text': t, 'audience': 'dm'} for i, (n, t) in enumerate(GIFTS)]
             + [{'id': 'potion-of-healing', 'name': 'Potion of Healing', 'type': 'Potion, common', 'text': 'Drink as a Bonus Action to regain 2d4 + 2 HP. The Mayor gives 2; Big Mitten’s sack holds 2 more.', 'audience': 'dm'}],
    'tables': [
        {'title': 'Midwinter Gifts', 'note': 'Each player rolls once at the feast.', 'columns': ['d12', 'Gift', 'What it does'], 'rows': [[str(i + 1), n, t] for i, (n, t) in enumerate(GIFTS)], 'audience': 'dm'},
        {'title': 'Winter-Road Events', 'note': 'Use when you’re ahead or the table needs a breather.', 'columns': ['d8', 'Event'], 'rows': [[str(i + 1), t] for i, t in enumerate(EVENTS)], 'audience': 'dm'},
        {'title': 'Encounter Scaling', 'note': 'XP totals per roster. Warmth = how much it takes to talk Rime down.', 'columns': ['Encounter', 'Target', '4 players', '5–6 players', '7–8 players', '9–10 players'], 'rows': SCALING_ROWS, 'audience': 'dm'},
        {'title': 'Festival Games (Scene 1)', 'note': 'One roll each, DC 12. Success = Heroic Inspiration.', 'columns': ['Game', 'Roll'], 'rows': [['Snowball toss', 'Dexterity (Sleight of Hand) or an attack roll'], ['Cocoa-chugging contest', 'Constitution saving throw'], ['Carol contest', 'Charisma (Performance)'], ['Gingerbread-house build', 'Intelligence check'], ['Sled race', 'Strength (Athletics) or Dexterity (Acrobatics)']], 'audience': 'dm'},
    ],
    'secrets': [{'title': 'Who Mistress Rime really is', 'html': SECRET_HTML}, {'title': 'The four Warmth items', 'html': WARMTH_HTML},
                {'title': 'The endings', 'html': f'<p><b>Talked down:</b></p>{ra(END_TALK)}<p><b>Defeated:</b></p>{ra(END_FIGHT)}'}],
    'handbook': {'title': 'Hollyhearth Heroes — Player Handbook', 'kicker': 'A Midwinter one-shot', 'lead': 'The village, the three rules, the carol, and the ten heroes to choose from.', 'audience': 'player', 'sections': HANDBOOK_SECTIONS, 'footer': ''},
    'pregens': [pc_record(h) for h in HEROES],
    'source': {'files': [], 'note': 'The Stolen Midwinter Star is an original fan-made one-shot for the Wildcat Gaming Guild, Wachter Middle School, written for the 2024 Dungeons & Dragons rules. Original characters and creatures; SRD 5.2.1 creatures used under CC-BY-4.0. Dungeons & Dragons is a trademark of Wizards of the Coast; this module is not affiliated with or endorsed by Wizards of the Coast.'},
}

def main():
    js = json.dumps(CAMPAIGN, ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(ROOT, 'src/data/midwinter.js'), 'w', encoding='utf-8') as f:
        f.write('/* The Stolen Midwinter Star: generated by tools/build_midwinter.py — do not edit. */\n'
                '(window.DM_BUNDLED_CAMPAIGNS = window.DM_BUNDLED_CAMPAIGNS || []).push(' + js + ');\n')
    with open(os.path.join(ROOT, 'campaigns', CID + '.dmatlas.json'), 'w', encoding='utf-8') as f:
        json.dump(CAMPAIGN, f, ensure_ascii=False, indent=1); f.write('\n')
    print('wrote', CID, '-', len(SESSIONS), 'scenes,', len(BESTIARY), 'stat blocks,', len(HEROES), 'pregens')

if __name__ == '__main__':
    main()
