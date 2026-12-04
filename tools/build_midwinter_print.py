#!/usr/bin/env python3
"""Print pack for "The Stolen Midwinter Star": character sheets, battle maps, DM module.

Writes HTML (and, with --pdf, PDFs via headless Chrome/Playwright) to
campaigns/the-stolen-midwinter-star/. Uses the same data as tools/build_midwinter.py.
"""
import os, sys, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_midwinter as M

OUT = os.path.join(M.ROOT, 'campaigns', M.CID)
e = M.e
AB = ['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA']
ABN = {'STR': 'Strength', 'DEX': 'Dexterity', 'CON': 'Constitution', 'INT': 'Intelligence', 'WIS': 'Wisdom', 'CHA': 'Charisma'}
SKILLS = [('Acrobatics', 'DEX'), ('Animal Handling', 'WIS'), ('Arcana', 'INT'), ('Athletics', 'STR'), ('Deception', 'CHA'), ('History', 'INT'),
          ('Insight', 'WIS'), ('Intimidation', 'CHA'), ('Investigation', 'INT'), ('Medicine', 'WIS'), ('Nature', 'INT'), ('Perception', 'WIS'),
          ('Performance', 'CHA'), ('Persuasion', 'CHA'), ('Religion', 'INT'), ('Sleight of Hand', 'DEX'), ('Stealth', 'DEX'), ('Survival', 'WIS')]
fm = M.fmt

# Sheet-only details: background, saving throws, skills (expertise), equipment, limited uses, spells.
EXTRA = {
    1: dict(bg='Artisan (origin feat: Crafter)', saves=['STR', 'CON'], skills=['Athletics', 'Perception', 'Investigation', 'Persuasion'], exp=[],
            gear='Chain mail, shield, warhammer, 2 handaxes, tinker’s tools, a sack of half-finished toys.',
            uses=[('Second Wind', 2), ('Action Surge', 1)], slots=[], spells=[], atk_notes={'Handaxe': 'Thrown 20/60 ft. Vex'}),
    2: dict(bg='Acolyte (origin feat: Magic Initiate)', saves=['WIS', 'CHA'], skills=['Insight', 'Religion', 'Medicine', 'Persuasion', 'Athletics'], exp=[],
            gear='Chain mail, shield, mace, holy symbol (a brass lantern), prayer book, 2 days of gingerbread.',
            uses=[('Channel Divinity', 2), ('Warding Flare', 3)], slots=[('1st', 4), ('2nd', 2)],
            spells=['Sacred Flame', 'Guidance', 'Light', 'Bless', 'Cure Wounds', 'Healing Word', 'Shield of Faith', 'Aid', 'Spiritual Weapon', 'Burning Hands', 'Faerie Fire', 'Scorching Ray', 'See Invisibility']),
    3: dict(bg='Charlatan (origin feat: Skilled)', saves=['DEX', 'INT'], skills=['Stealth', 'Sleight of Hand', 'Acrobatics', 'Perception', 'Investigation', 'Deception'], exp=['Stealth', 'Sleight of Hand'],
            gear='Leather armor, shortsword, shortbow and 20 arrows, thieves’ tools, a roll of shiny ribbon.',
            uses=[('Halfling Luck', None)], slots=[], spells=[], atk_notes={'Shortbow': 'Range 80/320 ft. Vex'}),
    4: dict(bg='Sage (origin feat: Magic Initiate)', saves=['INT', 'WIS'], skills=['Arcana', 'History', 'Investigation', 'Insight'], exp=[],
            gear='Dagger, spellbook, arcane focus (a peppermint stick), a thermos of cocoa.',
            uses=[], slots=[('1st', 4), ('2nd', 2)],
            spells=['Fire Bolt', 'Mage Hand', 'Light', 'Minor Illusion', 'Mage Armor', 'Magic Missile', 'Shield', 'Burning Hands', 'Scorching Ray', 'Misty Step']),
    5: dict(bg='Sailor (origin feat: Tavern Brawler)', saves=['STR', 'CON'], skills=['Athletics', 'Intimidation', 'Acrobatics', 'Perception'], exp=[],
            gear='Greataxe, 2 handaxes, the village Yule log, a very long scarf.',
            uses=[('Rage', 3), ('Relentless Endurance', 1), ('Adrenaline Rush', 2)], slots=[], spells=[], atk_notes={'Handaxe': 'Thrown 20/60 ft. Vex'}),
    6: dict(bg='Entertainer (origin feat: Musician)', saves=['DEX', 'CHA'], skills=['Acrobatics', 'Performance', 'Persuasion', 'Insight', 'History', 'Deception'], exp=['Performance', 'Persuasion'], jack=True,
            gear='Leather armor, dagger, light crossbow and 20 bolts, silver hand-bells (musical instrument), songbook.',
            uses=[('Bardic Inspiration', 3)], slots=[('1st', 4), ('2nd', 2)],
            spells=['Vicious Mockery', 'Light', 'Healing Word', 'Dissonant Whispers', 'Faerie Fire', 'Thunderwave', 'Heroism', 'Shatter'], atk_notes={'Light Crossbow': 'Range 80/320 ft. Slow'}),
    7: dict(bg='Noble (origin feat: Skilled)', saves=['WIS', 'CHA'], skills=['History', 'Persuasion', 'Athletics', 'Intimidation'], exp=[],
            gear='Chain mail, shield painted with a star, longsword, 2 javelins, holy symbol.',
            uses=[('Frost Breath', 2), ('Channel Divinity', 2), ('Lay on Hands (HP pool)', 15)], slots=[('1st', 3)],
            spells=['Divine Smite', 'Bless', 'Cure Wounds', 'Command', 'Heroism', 'Protection from Evil and Good', 'Shield of Faith'], atk_notes={'Javelin': 'Thrown 30/120 ft. Slow'}),
    8: dict(bg='Guide (origin feat: Magic Initiate)', saves=['STR', 'DEX'], skills=['Stealth', 'Survival', 'Perception', 'Nature', 'Animal Handling', 'Insight'], exp=['Survival'],
            gear='Studded leather, longbow and 20 arrows, scimitar, sled-whistle, rope.',
            uses=[('Hunter’s Mark (free)', 2)], slots=[('1st', 3)],
            spells=['Hunter’s Mark', 'Cure Wounds', 'Goodberry', 'Ensnaring Strike', 'Speak with Animals'], atk_notes={'Longbow': 'Range 150/600 ft. Slow. Archery +2 included'}),
    9: dict(bg='Hermit (origin feat: Healer)', saves=['INT', 'WIS'], skills=['Medicine', 'Religion', 'Nature', 'Perception'], exp=[],
            gear='Leather armor, wooden shield, quarterstaff cut from the Great Evergreen (druidic focus), herbalism kit.',
            uses=[('Wild Shape', 2), ('Frost’s Chill', 2)], slots=[('1st', 4), ('2nd', 2)],
            spells=['Shillelagh', 'Produce Flame', 'Ray of Frost', 'Healing Word', 'Cure Wounds', 'Entangle', 'Faerie Fire', 'Moonbeam', 'Spike Growth', 'Fog Cloud', 'Hold Person']),
    10: dict(bg='Wayfarer (origin feat: Lucky)', saves=['STR', 'DEX'], skills=['Insight', 'Stealth', 'Acrobatics', 'Athletics', 'Perception'], exp=[],
             gear='Quarterstaff, traveler’s clothes, a bag of roasted chestnuts.',
             uses=[('Focus Points', 3), ('Luck Points', 2)], slots=[], spells=['Prestidigitation']),
}

SPELLS = {
    'Sacred Flame': 'Cantrip · 60 ft. Target makes a Dex save or takes 1d8 Radiant.',
    'Guidance': 'Cantrip · touch · Concentration. Ally adds 1d4 to ability checks with one skill you pick.',
    'Light': 'Cantrip. An object glows with 20 ft. of bright light for 1 hour.',
    'Prestidigitation': 'Cantrip. Small magic tricks: sparks, warm a drink, clean a coat, a puff of snowflakes.',
    'Fire Bolt': 'Cantrip · 120 ft. Ranged spell attack, 1d10 Fire.',
    'Mage Hand': 'Cantrip · 30 ft. A floating hand moves light objects.',
    'Minor Illusion': 'Cantrip · 30 ft. Create a sound or a small still image.',
    'Vicious Mockery': 'Cantrip · 60 ft. Wis save or 1d6 Psychic and Disadvantage on its next attack.',
    'Shillelagh': 'Cantrip · Bonus Action. Staff uses Wisdom, deals 1d8 Force for 1 minute.',
    'Produce Flame': 'Cantrip · Bonus Action to light; hurl it as an action: ranged spell attack, 60 ft., 1d8 Fire.',
    'Ray of Frost': 'Cantrip · 60 ft. Ranged spell attack, 1d8 Cold, target’s Speed −10 ft.',
    'Bless': '1st · Concentration. Up to 3 allies add 1d4 to attack rolls and saving throws.',
    'Cure Wounds': '1st · touch. Heal 2d8 + your spell modifier.',
    'Healing Word': '1st · Bonus Action · 60 ft. Heal 2d4 + your spell modifier.',
    'Shield of Faith': '1st · Bonus Action · Concentration. One creature gets +2 AC.',
    'Burning Hands': '1st · 15-ft. Cone. Dex save, 3d6 Fire (half on success).',
    'Faerie Fire': '1st · Concentration · 20-ft. Cube. Dex save or glow: attacks against them have Advantage.',
    'Mage Armor': '1st · 8 hours. Your AC becomes 13 + Dex (15 for Pip).',
    'Magic Missile': '1st · 120 ft. Three darts that always hit, 1d4 + 1 Force each.',
    'Shield': '1st · Reaction when hit. +5 AC until your next turn.',
    'Dissonant Whispers': '1st · 60 ft. Wis save, 3d6 Psychic and it must run from you (half, no run, on success).',
    'Thunderwave': '1st · 15-ft. Cube. Con save, 2d8 Thunder and pushed 10 ft. (half, no push, on success).',
    'Heroism': '1st · Concentration. Ally can’t be Frightened and gains temporary HP each turn.',
    'Command': '1st · 60 ft. Wis save or obey a one-word command: Approach, Drop, Flee, Grovel or Halt.',
    'Protection from Evil and Good': '1st · Concentration. Fey, elementals, undead and fiends have Disadvantage to attack the target.',
    'Divine Smite': '1st · Bonus Action after a melee hit. +2d8 Radiant.',
    'Hunter’s Mark': '1st · Bonus Action · Concentration. +1d6 Force each time you hit the marked target.',
    'Goodberry': '1st. Ten berries; eating one restores 1 HP.',
    'Ensnaring Strike': '1st · Bonus Action after a weapon hit · Concentration. Str save or Restrained by vines, 1d6 Piercing each turn.',
    'Speak with Animals': '1st · 10 minutes. Talk with animals (yes — including yetis).',
    'Entangle': '1st · Concentration · 20-ft. square. Str save or Restrained by vines.',
    'Fog Cloud': '1st · Concentration. A 20-ft.-radius cloud blocks sight.',
    'Aid': '2nd. Up to 3 allies gain +5 HP and +5 maximum HP for 8 hours.',
    'Spiritual Weapon': '2nd · Bonus Action · Concentration. A floating weapon attacks: spell attack, 1d8 + mod Force.',
    'Scorching Ray': '2nd. Three rays, ranged spell attack each, 2d6 Fire each.',
    'See Invisibility': '2nd · 1 hour. See invisible creatures and objects.',
    'Misty Step': '2nd · Bonus Action. Teleport up to 30 ft.',
    'Shatter': '2nd · 10-ft. Sphere. Con save, 3d8 Thunder (half on success).',
    'Moonbeam': '2nd · Concentration. 5-ft. beam: Con save, 2d10 Radiant (half on success). Move it on later turns.',
    'Spike Growth': '2nd · Concentration · 20-ft. radius. Moving through it deals 2d4 Piercing per 5 ft.',
    'Hold Person': '2nd · Concentration · 60 ft. Wis save or Paralyzed; it repeats the save each turn.',
}

def boxes(n): return '<span class="boxes">' + '☐' * n + '</span>'

def weapon_rows(h):
    rows = []
    notes = EXTRA[h['n']].get('atk_notes', {})
    for w in h['weapons']:
        name = w.get('name') or w['ref'].replace('-', ' ').title()
        # compute like DM Atlas does
        srd = SRD_W.get(w['ref'], {})
        dmg = w.get('damage') or srd.get('damage', '')
        dtype = w.get('damageType') or srd.get('damageType', '')
        kind = w.get('kind') or srd.get('kind', 'Melee')
        props = srd.get('propList', []) if not w.get('name') else []
        finesse = any(p.startswith('Finesse') for p in props)
        s, d = h['mods'][0], h['mods'][1]
        mod = max(s, d) if finesse else (d if kind == 'Ranged' else s)
        cat = srd.get('category', 'Simple')
        prof = w.get('profOverride') == 'yes' or (cat == 'Simple' and h['simple']) or (cat == 'Martial' and h['martial']) or w['ref'] in h.get('profW', [])
        atk = mod + (2 if prof else 0) + w.get('atkExtra', 0)
        dm = mod + w.get('dmgExtra', 0)
        vers = srd.get('versatile')
        mastery = srd.get('mastery', '') if not w.get('name') else ''
        note = notes.get(name, '') or w.get('extraNote', '')
        if vers: note = (note + '; ' if note else '') + f'two hands: {vers} + {dm}'
        rows.append(f'<tr><td><b>{e(name)}</b></td><td>{fm(atk)}</td><td>{dmg} {fm(dm).replace("+", "+ ").replace("−", "− ")} {e(dtype)}</td><td>{e(mastery)}</td><td>{e(note)}</td></tr>')
    return ''.join(rows)

def sheet(h):
    x = EXTRA[h['n']]
    exp = set(x['exp']); prof = set(x['skills']); saves = set(x['saves'])
    mods = dict(zip(AB, h['mods']))
    abil = ''.join(f'<div class="ab"><div class="abn">{ABN[a]}</div><div class="abm">{fm(m)}</div><div class="abs">{10 + 2 * m}</div>'
                   f'<div class="abv">Save {fm(m + (2 if a in saves else 0))}{" ●" if a in saves else ""}</div></div>' for a, m in mods.items())
    def sk(n, a):
        b = mods[a] + (4 if n in exp else 2 if n in prof else (1 if x.get('jack') else 0))
        mark = '◆' if n in exp else '●' if n in prof else '○'
        return f'<li><span>{mark} {e(n)} <small>({a})</small></span><b>{fm(b)}</b></li>'
    skills = '<ul class="skills">' + ''.join(sk(n, a) for n, a in SKILLS) + '</ul>'
    uses = ''.join(f'<div class="use"><b>{e(n)}</b> {boxes(c) if c and c <= 5 else ("____ / " + str(c)) if c else "(each long rest)"}</div>' for n, c in x['uses'])
    slots = ''.join(f'<div class="use"><b>{s}-level slots</b> {boxes(c)}</div>' for s, c in x['slots'])
    spells = ''
    if x['spells']:
        spells = '<div class="box spells"><h3>Spells' + (f' · Save DC {h["saveDc"]} · Spell attack +{h["spellAtk"]}' if h.get('saveDc') else '') + '</h3><ul>' + ''.join(f'<li><b>{e(s)}</b> — {e(SPELLS[s])}</li>' for s in x['spells']) + '</ul></div>'
    fl = [f for f in h['feats'] if not (x['spells'] and (f.startswith('Cantrips:') or f.startswith('Spell slots')))]
    feats = '<ul>' + ''.join(f'<li>{e(f)}</li>' for f in fl) + '</ul>'
    dense = ' dense' if len(x['spells']) > 10 else ''
    return f'''<section class="sheet{dense}">
<header><div><div class="kick">The Stolen Midwinter Star · Hero {h["n"]} of 10</div><h1>{e(h["name"])}</h1>
<div class="sub">{e(h["species"])} · {e(h["cls"])} · Level 3 · {e(x["bg"])}</div></div>
<div class="player">Player name<span></span></div></header>
<p class="look">{e(h["look"])}</p>
<div class="stats">
<div class="stat big"><span>Armor Class</span><b>{h["ac"]}</b></div>
<div class="stat big hp"><span>Hit Points (max {h["hp"]})</span><b class="write"></b><small>Temp HP: ____</small></div>
<div class="stat"><span>Speed</span><b>{e(h["speed"])}</b></div>
<div class="stat"><span>Initiative</span><b>{fm(h["init"])}</b></div>
<div class="stat"><span>Passive Perception</span><b>{h["pp"]}</b></div>
<div class="stat"><span>Proficiency</span><b>+2</b></div>
<div class="stat"><span>Hit Dice</span><b>3 left</b><small>{boxes(3)}</small></div>
<div class="stat"><span>Death Saves</span><small>✔ {boxes(3)}<br>✘ {boxes(3)}</small></div>
</div>
<div class="abil">{abil}</div>
<div class="cols">
<div class="box"><h3>Skills <small>● proficient ◆ expert</small></h3>{skills}</div>
<div>
<div class="box"><h3>Attacks</h3><table class="atk"><thead><tr><th>Weapon</th><th>To hit</th><th>Damage</th><th>Mastery</th><th>Notes</th></tr></thead><tbody>{weapon_rows(h)}</tbody></table></div>
<div class="box"><h3>What you can do</h3>{feats}</div>
<div class="box"><h3>Track it</h3>{uses}{slots}<div class="use"><b>Heroic Inspiration</b> {boxes(1)}</div></div>
<div class="box gear"><h3>Gear</h3><p>{e(x["gear"])}</p></div>
</div></div>
{spells}
<div class="box notes"><h3>Notes, loot &amp; Midwinter Gift</h3><div class="lines"></div></div>
<footer>On your turn: move + one action (+ maybe a Bonus Action). To try something hard: roll d20 + your bonus and tell the DM the total.</footer>
</section>'''

SHEET_CSS = '''
@page{size:letter;margin:.4in}
*{box-sizing:border-box}body{font:10.5pt/1.32 Georgia,"Times New Roman",serif;color:#1d1a16;margin:0}
.cover{page-break-after:always;text-align:center;padding-top:2.2in}.cover h1{font-size:34pt;margin:0;color:#8a1f1f}.cover p{font-size:13pt}
.sheet{page-break-after:always;border:3px double #8a1f1f;border-radius:10px;padding:.14in .2in .3in;height:10.05in;position:relative;overflow:hidden}
header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid #1f5a3a;padding-bottom:4px}
.kick{font-size:8pt;letter-spacing:.08em;text-transform:uppercase;color:#1f5a3a}h1{font-size:21pt;margin:0;color:#8a1f1f}.sub{font-size:10pt;font-style:italic}
.player{font-size:8pt;text-align:right}.player span{display:block;width:2.1in;border-bottom:1px solid #555;height:20px}
.look{margin:4px 0 6px;font-style:italic;font-size:9.5pt}
.stats{display:grid;grid-template-columns:repeat(9,1fr);gap:5px;margin-bottom:6px}
.stat{border:1.5px solid #1f5a3a;border-radius:7px;text-align:center;padding:3px 2px;min-height:.62in}.stat span{display:block;font-size:7pt;text-transform:uppercase;letter-spacing:.04em;color:#1f5a3a}
.stat b{font-size:17pt;display:block}.stat.big b{font-size:22pt}.stat.hp{grid-column:span 2}.stat small{font-size:8pt;display:block}.stat b.write{height:28px}
.abil{display:grid;grid-template-columns:repeat(6,1fr);gap:5px;margin-bottom:6px}
.ab{border:1.5px solid #8a1f1f;border-radius:8px;text-align:center;padding:2px}.abn{font-size:7.5pt;text-transform:uppercase}.abm{font-size:18pt;font-weight:bold}.abs{font-size:8pt;border:1px solid #999;border-radius:8px;width:30px;margin:0 auto}.abv{font-size:8pt;margin-top:2px}
.cols{display:grid;grid-template-columns:1.55in 1fr;gap:6px}
.box{border:1px solid #9b8c74;border-radius:7px;padding:3px 7px;margin-bottom:5px;break-inside:avoid}.box h3{margin:0 0 2px;font-size:10pt;color:#1f5a3a;text-transform:uppercase;letter-spacing:.04em}.box h3 small{text-transform:none;color:#555;font-weight:normal}
.box ul{margin:0;padding-left:15px}.box li{margin:1px 0;font-size:9pt}
ul.skills{list-style:none;padding:0}ul.skills li{display:flex;justify-content:space-between;font-size:8.6pt;border-bottom:1px dotted #ccc;margin:0}ul.skills small{color:#777}
table.atk{width:100%;border-collapse:collapse;font-size:8.8pt}table.atk th{text-align:left;font-size:7.5pt;text-transform:uppercase;color:#555;border-bottom:1px solid #999}table.atk td{padding:2px 3px;border-bottom:1px dotted #ccc}
.use{font-size:9pt;margin:1px 0}.boxes{letter-spacing:2px;font-size:12pt}
.spells ul{columns:2;column-gap:14px}.spells li{font-size:7.9pt;line-height:1.22;break-inside:avoid}
.notes .lines{height:.45in;background:repeating-linear-gradient(transparent 0 17px,#bbb 17px 18px)}

.dense .spells li{font-size:7.5pt;line-height:1.15}.dense .notes .lines{height:.3in}.dense .box li{font-size:8.6pt}.dense .stat{min-height:.55in}
footer{font-size:8pt;text-align:center;color:#555;border-top:1px solid #ccc;padding-top:2px;position:absolute;left:.2in;right:.2in;bottom:.06in}
'''

def sheets_html():
    cover = ('<section class="cover"><h1>The Stolen Midwinter Star</h1><p><b>Hero Character Sheets</b> — one page per player</p>'
             '<p>Hand out heroes in order: 1–4 for four players, then add the next hero for each extra player.</p>'
             '<p style="font-size:10pt">' + ' · '.join(f'{h["n"]}. {e(h["name"])} ({e(h["cls"].split(" (")[0])})' for h in M.HEROES) + '</p>'
             '<p style="font-size:9pt;color:#555">Level 3 · D&amp;D 2024 rules (5.5e). Original characters; SRD 5.2.1 rules (CC-BY-4.0).</p></section>')
    return f'<!doctype html><html><head><meta charset="utf-8"><title>Midwinter Star — Hero Character Sheets</title><style>{SHEET_CSS}</style></head><body>{cover}' + ''.join(sheet(h) for h in M.HEROES) + '</body></html>'

# ------------------------------------------------------------------ maps
GW, GH = 20, 15  # squares (5 ft each)

def grid():
    g = [f'<line x1="{x}" y1="0" x2="{x}" y2="{GH}"/>' for x in range(GW + 1)] + [f'<line x1="0" y1="{y}" x2="{GW}" y2="{y}"/>' for y in range(GH + 1)]
    return '<g stroke="#3b4a5a" stroke-opacity=".35" stroke-width=".025">' + ''.join(g) + '</g>'

def label(x, y, t, size=.42, fill='#1d2a38', anchor='middle', weight='bold'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-family="Georgia,serif" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" paint-order="stroke" stroke="{'#0d1824' if fill == '#fff' else '#fff'}" stroke-width=".09">{e(t)}</text>'

def pine(x, y, r):
    return (f'<g><polygon points="{x},{y - r} {x - r * .8},{y + r * .55} {x + r * .8},{y + r * .55}" fill="#2f6b43" stroke="#1d4a2c" stroke-width=".05"/>'
            f'<polygon points="{x},{y - r * .5} {x - r * .6},{y + r * .25} {x + r * .6},{y + r * .25}" fill="#3e8556" opacity=".7"/></g>')

def candy_tree(x, y, r=.45):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#b51f2a" stroke-width=".06"/>'
            f'<path d="M{x - r * .7} {y - r * .7} L{x + r * .7} {y + r * .7} M{x - r} {y} L{x} {y + r} M{x} {y - r} L{x + r} {y}" stroke="#d12f3a" stroke-width=".13"/></g>')

def rect(x, y, w, h, fill, stroke='#333', sw=.06, rx=.1, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

def map_square():
    s = [rect(0, 0, GW, GH, '#eef4f9', 'none', 0, 0)]
    for x0 in range(0, 20, 4): s.append(rect(x0 + .2, 0, 3.4, 1.2, '#c9a27a', '#6b4b2e'))  # houses along the top
    s.append(label(10, .8, 'Village houses', .38))
    s.append('<circle cx="10" cy="7.5" r="2.6" fill="#dbe9d4" stroke="#8aa77c" stroke-width=".05"/>' + pine(10, 7.4, 2.1))
    s.append('<polygon points="10,4.9 10.25,5.45 10.85,5.5 10.4,5.85 10.55,6.45 10,6.1 9.45,6.45 9.6,5.85 9.15,5.5 9.75,5.45" fill="#f2c230" stroke="#9c7a10" stroke-width=".04"/>')
    for a in range(8):
        import math
        x, y = 10 + 3.1 * math.cos(a * math.pi / 4), 7.5 + 3.1 * math.sin(a * math.pi / 4)
        s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".18" fill="#f5d36b" stroke="#7a5c12" stroke-width=".04"/>')
    s.append(label(10, 10.9, 'The Great Evergreen', .45))
    s += [rect(1.5, 2.5, 3, 1.4, '#e7c7a1'), label(3, 3.35, 'Cocoa stall', .34), rect(1.5, 5, 3, 1.4, '#e7c7a1'), label(3, 5.85, 'Cocoa stall', .34)]
    s += [rect(14.5, 2.5, 4, 1.1, '#f3e2c4'), rect(14.5, 4.4, 4, 1.1, '#f3e2c4'), label(16.5, 6.3, 'Gingerbread contest', .36)]
    for x in (15, 16.2, 17.4):
        for y in (2.55, 4.45):
            s.append(f'<polygon points="{x},{y + .95} {x + .45},{y + .2} {x + .9},{y + .95}" fill="#b8742f" stroke="#6d4012" stroke-width=".04"/>')
    s += [rect(13, 11, 5.5, 3.3, '#d7c2e6', '#5b3a7a'), label(15.75, 12.8, 'Carol stage', .4)]
    s.append('<polygon points="0,10.5 5.5,15 0,15" fill="#ffffff" stroke="#9fb5c8" stroke-width=".05"/>' + label(1.8, 14.3, 'Sled hill', .36))
    s.append(label(19.6, 8.2, 'To the Peppermint Wood →', .36, anchor='end'))
    return 'Hollyhearth Square', 'Scene 1 · Festival games, the theft and the gingerbread diversion.', ''.join(s)

TREES = [(2, 2), (4.5, 1.5), (7, 3), (9.5, 1.2), (12, 2.5), (15, 1.5), (18, 2.8), (1.5, 6), (5.5, 5.5), (8.5, 6.5), (3, 9.5), (6.5, 9), (1.8, 13), (5, 12.5), (8.5, 13.5),
         (11, 12.8), (17.8, 6.5), (16, 4.5), (18.5, 12.5), (17, 14), (10.5, 4.6), (13.5, 5), (7.8, 11.2), (14.2, 13.6)]

def map_wood():
    s = [rect(0, 0, GW, GH, '#f6f8fb', 'none', 0, 0)]
    s.append('<path d="M0 8 C4 7 6 9.5 9 8.5 S15 7.5 20 8.2" fill="none" stroke="#c9d6e2" stroke-width="1.4" stroke-linecap="round"/>')
    for d in ['M2 3.6 q2 -1 4 0 q-1 1.5 -4 0z', 'M9 9.8 q2.5 -1.2 4.5 .3 q-1.5 1.6 -4.5 -.3z', 'M15 2.8 q1.8 -.8 3.4 .2 q-1 1.2 -3.4 -.2z']:
        s.append(f'<path d="{d}" fill="#ffffff" stroke="#a9bccd" stroke-width=".06" stroke-dasharray=".2 .12"/>')
    s.append(label(4, 4.6, 'Snowdrift', .3, weight='normal') + label(11.2, 11.2, 'Snowdrift', .3, weight='normal'))
    s.append('<ellipse cx="14.5" cy="10" rx="3.2" ry="2.1" fill="#bfe0f2" stroke="#6aa3c4" stroke-width=".07"/>' + label(14.5, 10.15, 'Frozen pond', .4))
    s.append(rect(10.5, 6.6, 2.6, .45, '#8a6440', '#4d3520', .04, .2) + label(11.8, 6.35, 'Fallen log', .28, weight='normal'))
    s += [candy_tree(x, y) for x, y in TREES]
    s.append(label(.4, 8.9, '← From Hollyhearth', .34, anchor='start') + label(19.6, 7.4, 'To the toy workshop →', .34, anchor='end'))
    return 'The Peppermint Wood', 'Scene 2 · Peppermint trees give half cover. Snowdrifts are difficult terrain. Dashing on the pond: DC 10 Dex save or Prone.', ''.join(s)

def map_workshop():
    s = [rect(0, 0, GW, GH, '#d9dde2', 'none', 0, 0), rect(1, 1, 18, 13, '#eadfcf', '#3b2a1a', .25, 0)]
    s.append('<path d="M11 1 V7.5 M11 9.5 V14 M11 7.5 H19 M15 1 V5" stroke="#3b2a1a" stroke-width=".22" fill="none"/>')  # inner walls
    s.append(rect(14.95, 4.9, .1, 0.1, '#3b2a1a'))
    s.append(rect(10.85, 7.5, .3, 2, '#7a4b25', '#3b2a1a', .05, 0) + label(10.4, 8.7, 'Bell door', .3, anchor='end'))
    for i, c in enumerate(['#c62b2b', '#2e7d32', '#e0b020', '#b8c2cc', '#2a59b5']):
        s.append(f'<circle cx="9.7" cy="{7.65 + i * .4:.2f}" r=".16" fill="{c}" stroke="#222" stroke-width=".03"/>')
    s.append(rect(0.8, 6.5, .4, 2, '#f4efe7', '#3b2a1a', .05, 0) + label(1.5, 6.2, 'Front door', .3, anchor='start'))
    for y in (1.3, 13.2): s.append(rect(2, y, 8, .55, '#9c6b3d', '#4d3520', .04, .05))
    s.append(label(6, 2.5, 'Toy shelves', .3, weight='normal'))
    s.append(rect(4, 6.2, 3.5, 1, '#b07a45', '#4d3520') + label(5.75, 6.85, 'Counter', .32))
    s.append(rect(11.5, 1.5, 3, 1, '#a0703f', '#4d3520') + label(13, 3.1, 'Workbench', .32))
    s.append(rect(15.4, 1.4, 1.2, 2, '#c9b3d9', '#4d3520') + label(17.2, 4.4, 'Small bedroom', .32))
    s.append(rect(1.2, 10, 1.2, 2, '#8d8d8d', '#333') + label(2.8, 11.2, 'Fireplace & chimney', .28, anchor='start', weight='normal'))
    for x in (3.5, 5.5, 7.5):
        s.append(f'<circle cx="{x}" cy="10.5" r=".35" fill="#d9b48a" stroke="#4d3520" stroke-width=".04"/>')
    s.append(label(5.5, 11.6, 'Rocking horses & toy trains', .28, weight='normal'))
    for i in range(6):
        x = 12 + i * 1.2
        s.append(f'<g><rect x="{x}" y="12.1" width=".7" height="1.2" rx=".12" fill="#c62b2b" stroke="#222" stroke-width=".04"/><rect x="{x}" y="11.7" width=".7" height=".45" fill="#1f3c8a"/></g>')
    s.append(label(15.3, 11.3, 'Nutcracker soldiers', .34))
    s.append('<path d="M11.3 8.5 C13 9 15 10 17.5 9.3" stroke="#e9c446" stroke-width=".12" stroke-dasharray=".25 .2" fill="none"/>' + label(17.2, 8.9, 'Star-light trail → back door', .28, anchor='end', weight='normal'))
    s.append(rect(18.8, 8.6, .4, 1.6, '#f4efe7', '#3b2a1a', .05, 0))
    return 'The Frozen Toy Workshop', 'Scene 3 · The five bells hang beside the inner door. The back room holds the clockwork guard.', ''.join(s)

def map_bridge():
    s = [rect(0, 0, GW, GH, '#f3f7fb', 'none', 0, 0)]
    s.append('<defs><linearGradient id="ch" x1="0" x2="1"><stop offset="0" stop-color="#5f7f9e"/><stop offset=".5" stop-color="#1d2f45"/><stop offset="1" stop-color="#5f7f9e"/></linearGradient></defs>')
    s.append('<path d="M4 0 C3.6 4 4.4 9 4 15 L16 15 C16.4 10 15.6 5 16 0 Z" fill="url(#ch)"/>')
    s.append('<path d="M6.5 11.5 q3 -1 6 0 q-3 1.6 -6 0z" fill="#dfe9f2" opacity=".85"/>' + label(9.5, 12.95, 'Snowbank, 20 ft below', .3, weight='normal'))
    s.append(rect(4, 6.5, 12, 2, '#a8d2ec', '#4b7c9e', .08, .05))
    s.append('<path d="M7 6.6 l.5 .9 l-.4 .6 M10.6 8.4 l.3 -.8 l.6 -.3 M13.2 6.6 l-.2 1" stroke="#2c5674" stroke-width=".05" fill="none"/>')
    s.append(label(10, 6.2, 'Ice bridge — 60 ft', .38, fill='#fff'))
    for x, y, r in [(1.5, 3, .7), (2.3, 11.5, .55), (18, 2.5, .8), (17.5, 12, .6)]:
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9aa3ab" stroke="#5b636b" stroke-width=".05"/>')
    s.append(label(2, 7.9, 'Cliff edge', .34) + label(18, 7.9, 'Cliff edge', .34) + label(10, 2.5, 'Deep chasm', .45, fill='#fff'))
    s.append(label(19.6, 14.4, 'Path up to the Glacier Palace →', .32, anchor='end'))
    return 'The Yeti’s Bridge', 'Scene 4 · Crossing: DC 12 Acrobatics or Athletics, or slip into the snowbank (2d6) and climb back (DC 12 Athletics).', ''.join(s)

def map_palace():
    s = [rect(0, 0, GW, GH, '#cfe3f1', 'none', 0, 0), rect(1, 1, 18, 13, '#e9f4fb', '#7fb2d4', .3, .4)]
    s.append(rect(7.5, 1.3, 5, 2.4, '#d3ebfa', '#5e95ba', .08, .2) + label(10, 4.2, 'Throne dais', .34))
    s.append('<path d="M9.3 1.6 h1.4 v1.3 h-1.4z" fill="#a9d6f2" stroke="#3f7aa3" stroke-width=".06"/>' + label(10, 2.5, 'Throne', .26))
    s.append('<circle cx="12" cy="2.5" r=".45" fill="#fff6c8" stroke="#c9a227" stroke-width=".07"/>' + label(13.4, 2.65, 'Star orb', .3, anchor='start'))
    for y in (5, 8.5, 12):
        for x in (4, 16):
            s.append(f'<circle cx="{x}" cy="{y}" r=".6" fill="#bfe2f7" stroke="#5e95ba" stroke-width=".07"/>')
    s.append(label(4, 6.3, 'Ice pillar', .26, weight='normal'))
    for x, y in [(6, 6), (13, 7), (8, 10.5), (12.5, 11)]:
        s.append(f'<rect x="{x}" y="{y}" width="2" height="2" fill="none" stroke="#5e95ba" stroke-width=".05" stroke-dasharray=".15 .1"/>')
    s.append(label(10, 9.6, 'Dashed squares: where icicles fall', .28, weight='normal'))
    s.append(rect(9, 13.6, 2, .7, '#cfe3f1', '#7fb2d4', .08, 0) + label(10, 14.75, 'Entrance', .32))
    s.append(label(1.3, .7, 'Mirror-ice walls', .3, anchor='start', weight='normal'))
    return 'The Glacier Palace', 'Scene 5 · Falling icicles on initiative 20 (DC 12 Dex save or 2d6 Piercing). The Star orb: AC 15, 20 HP.', ''.join(s)

MAPS = [map_square, map_wood, map_workshop, map_bridge, map_palace]

def svg(inner, vb):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}{grid()}</svg>'

MAP_CSS = '''
@page{size:letter landscape;margin:.25in}
*{box-sizing:border-box}body{margin:0;font:11pt Georgia,serif;color:#1d1a16}
.pg{page-break-after:always;height:8in;display:flex;flex-direction:column}
.pg h1{font-size:15pt;margin:0;color:#8a1f1f}.pg p{margin:1px 0 4px;font-size:9.5pt}
.full svg{width:10.5in;height:7.2in;display:block;margin:0 auto}
.tile svg{width:10in;height:7.5in;display:block;margin:0 auto;outline:1px dashed #888}
.tile .cap{font-size:8pt;color:#555;display:flex;justify-content:space-between}
.cover{text-align:center;justify-content:center}.cover h1{font-size:30pt}
'''

def maps_html():
    pages = ['<section class="pg cover"><h1>The Stolen Midwinter Star — Battle Maps</h1><p>Each map comes as one overview page, then four tiles printed at <b>1 inch = 5 feet</b> for miniatures.</p>'
             '<p>To build a big map, print the four tiles at 100% (“Actual size”), trim the dashed edges, and tape them A1 | A2 over B1 | B2.</p><p>The maps are player-safe: no secrets on them.</p></section>']
    for fn in MAPS:
        title, cap, inner = fn()
        pages.append(f'<section class="pg full"><h1>{e(title)}</h1><p>{e(cap)} Grid: 1 square = 5 ft. (100 × 75 ft.)</p>{svg(inner, f"0 0 {GW} {GH}")}</section>')
        for name, (x, y) in [('A1', (0, 0)), ('A2', (10, 0)), ('B1', (0, 7.5)), ('B2', (10, 7.5))]:
            pages.append(f'<section class="pg tile"><div class="cap"><b>{e(title)} — tile {name} of 4</b><span>Print at 100% · 1 inch = 5 ft. · tape A1 | A2 over B1 | B2</span></div>{svg(inner, f"{x} {y} 10 7.5")}</section>')
    return f'<!doctype html><html><head><meta charset="utf-8"><title>Midwinter Star — Battle Maps</title><style>{MAP_CSS}</style></head><body>' + ''.join(pages) + '</body></html>'

# ------------------------------------------------------------------ DM module (paper copy)
MOD_CSS = '''
@page{size:letter;margin:.55in .6in}
body{font:10.5pt/1.4 Georgia,serif;color:#1d1a16;margin:0}
h1{font-size:28pt;color:#8a1f1f;margin:0}h2{font-size:17pt;color:#8a1f1f;border-bottom:2px solid #1f5a3a;margin:18px 0 6px;page-break-after:avoid}
h3{font-size:12.5pt;color:#1f5a3a;margin:12px 0 4px;page-break-after:avoid}h4{margin:8px 0 3px}
.cover{text-align:center;padding-top:2in;page-break-after:always}.cover p{font-size:12pt}
blockquote.readaloud{background:#fff6dc;border:1px solid #b8933f;border-left:6px solid #b8933f;border-radius:6px;padding:6px 10px;margin:6px 0;font-style:italic;break-inside:avoid}
table{border-collapse:collapse;width:100%;margin:6px 0;font-size:9.2pt;break-inside:avoid}th,td{border:1px solid #b9ad97;padding:3px 5px;text-align:left;vertical-align:top}th{background:#efe6d3}
.callout{background:#efe3fb;border-left:4px solid #5b3a7a;padding:4px 8px;border-radius:5px}
.enc{background:#f7e2dc;border-left:4px solid #a52a2a;padding:4px 8px;border-radius:5px;margin:4px 0;break-inside:avoid;font-size:9.6pt}
.scene{page-break-before:always}.dm{font-size:8pt;color:#8a1f1f;text-transform:uppercase;letter-spacing:.06em}
.stat{border-top:3px solid #8a1f1f;border-bottom:3px solid #8a1f1f;padding:4px 8px;margin:10px 0;break-inside:avoid;background:#fbf8f1}
.stat h3{color:#8a1f1f;margin:0}.stat .meta{font-style:italic;margin:0 0 3px}.stat table{width:auto;margin:3px 0}.stat td,.stat th{text-align:center;padding:1px 7px}
.stat p{margin:2px 0}.cols2{columns:2;column-gap:20px}
.checklist li{margin:3px 0}
'''

def statblock(b):
    ab = '<table><tr>' + ''.join(f'<th>{a[0]}</th>' for a in b['abilities']) + '</tr><tr>' + ''.join(f'<td>{a[1]} ({a[2]})</td>' for a in b['abilities']) + '</tr></table>'
    secs = ''.join(f'<p><b><i>{e(s["title"])}</i></b></p>' + ''.join(f'<p><b><i>{e(x["name"])}.</i></b> {e(x["text"])}</p>' for x in s['entries']) for s in b['sections'])
    return (f'<div class="stat"><h3>{e(b["name"])}</h3><p class="meta">{e(b["meta"])}</p><p><b>AC</b> {b["ac"]} · <b>Initiative</b> {b["init"]} · <b>HP</b> {b["hp"]} ({b["hpDice"]}) · <b>Speed</b> {e(b["speed"])}</p>'
            f'{ab}' + ''.join(f'<p>{e(l)}</p>' for l in b['lines']) + secs + f'<p><i>{e(b["description"])}</i></p></div>')

def module_html():
    C = M.CAMPAIGN
    out = [f'<section class="cover"><h1>{e(C["title"])}</h1><p><i>{e(C["subtitle"])}</i></p><p>{e(C["summary"])}</p>'
           f'<p>Level 3 · 4–10 players · about 2½ hours · D&amp;D 2024 rules</p><p class="dm">For the Dungeon Master only</p></section>']
    out.append('<h2>Before the session — print &amp; prep checklist</h2><ul class="checklist">' + ''.join(f'<li>☐ {x}</li>' for x in [
        'Print one character sheet per player (heroes 1–4 for four players; add the next hero for each extra player).',
        'Print the battle maps you need (overview pages, or the 1-inch tiles for miniatures).',
        'Print this module, or run it from DM Atlas → Campaigns → The Stolen Midwinter Star.',
        'Cut out the Warmth item cards and the Long Night clock (last pages) and keep them behind your screen.',
        'In DM Atlas: Party → 🎁 Load pregenerated heroes, picking the number of players at the table.',
        'Bring sweets (optional): a real peppermint for the kid who bribes Big Mitten is a big hit.']) + '</ul>')
    for o in C['overview']: out.append(f'<h2>{e(o["title"])}</h2>{o["html"]}')
    out.append('<h2>The secret</h2>' + C['secrets'][0]['html'] + '<h3>The four Warmth items</h3>' + C['secrets'][1]['html'])
    for s in C['sessions']:
        out.append(f'<section class="scene"><h2>Scene {s["number"]}: {e(s["title"])}</h2><p><i>{e(s["summary"])}</i></p>')
        for sc in s['scenes']:
            out.append(f'<h3>{e(sc["title"])}</h3>{sc["html"]}')
            for en in sc['encounters']:
                out.append(f'<div class="enc"><b>⚔ {e(en["enemies"])}</b> — {e(en["difficulty"])}. {e(en.get("tactics", ""))}</div>')
        out.append('</section>')
    out.append('<section class="scene"><h2>NPCs</h2>' + M.table(['NPC', 'Role', 'Look & voice', 'Wants', 'Knows'], [[f'<b>{e(n["name"])}</b>', e(n['role']), e(n['look'] + ' ' + n['voice']), e(n['wants']), e(n['knows'])] for n in M.NPCS]) + '</section>')
    out.append('<section class="scene"><h2>Bestiary</h2><p>SRD 5.2.1 creatures used as written (stat blocks in DM Atlas → Rules &amp; References or the SRD): Goblin Warrior (Snow Goblin), Goblin Boss (Big Mitten), Winter Wolf (Old Snowjaw, Sleet, Frostfang), Dire Wolf, Ice Mephit, Polar Bear.</p><div>' + ''.join(statblock(b) for b in M.BESTIARY) + '</div></section>')
    for t in C['tables']:
        out.append(f'<h2>{e(t["title"])}</h2><p>{e(t["note"])}</p>' + M.table(t['columns'], [[e(c) for c in r] for r in t['rows']]))
    cards = ''.join(f'<td style="width:50%;height:1.6in;text-align:center;font-size:12pt"><b>WARMTH ITEM</b><br>{x}</td>' for x in ['Bettina’s unsent festival invitation, addressed to Rosie Pellwick', 'A crayon drawing: “Me at the Festival — someday”', 'A little music box that plays “The Five Lights of Midwinter”', 'Bumble the yeti (if befriended)'])
    out.append('<section class="scene"><h2>Cut-outs: Warmth items &amp; the Long Night clock</h2><table><tr>' + cards[:len(cards) // 2] + '</tr><tr>' + cards[len(cards) // 2:] + '</tr></table>'
               '<h3>The Long Night clock</h3><p style="font-size:30pt;letter-spacing:12px;text-align:center">☐☐☐☐☐☐</p>'
               '<h3>Warmth track</h3><p style="font-size:30pt;letter-spacing:12px;text-align:center">☐☐☐☐☐</p><p style="text-align:center">4–5 players: 3 · 6–8 players: 4 · 9–10 players: 5</p></section>')
    out.append(f'<p style="font-size:8pt;color:#555;margin-top:20px">{e(C["source"]["note"])}</p>')
    return f'<!doctype html><html><head><meta charset="utf-8"><title>Midwinter Star — DM Module</title><style>{MOD_CSS}</style></head><body>' + ''.join(out) + '</body></html>'

# ------------------------------------------------------------------ SRD weapons (for attack math on sheets)
def load_srd_weapons():
    import json
    import subprocess
    js = 'global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.DM_SRD.weapons))'
    r = subprocess.run(['node', '-e', js, os.path.join(M.ROOT, 'src/data/srd.js')], capture_output=True, text=True, check=True)
    return {w['id']: w for w in json.loads(r.stdout)}
SRD_W = load_srd_weapons()

FILES = [('Midwinter_Character_Sheets', sheets_html), ('Midwinter_Battle_Maps', maps_html), ('Midwinter_DM_Module', module_html)]

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in FILES:
        with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8') as f: f.write(fn())
    print('wrote HTML to', OUT)
    if '--pdf' in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
            pg = b.new_page()
            for name, _ in FILES:
                pg.goto('file://' + os.path.join(OUT, name + '.html')); pg.wait_for_timeout(300)
                pg.pdf(path=os.path.join(OUT, name + '.pdf'), prefer_css_page_size=True, print_background=True)
                print('pdf', name, os.path.getsize(os.path.join(OUT, name + '.pdf')), 'bytes')
            b.close()

if __name__ == '__main__':
    main()
