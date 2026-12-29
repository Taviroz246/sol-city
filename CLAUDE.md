# Suryanaut (called "Sol City" until 0.27)

Sol City is still the lost city in the story. The repo, the address and the save keys keep the old name on purpose.

Mobile-first mining and exploration game. One self-contained `index.html`: canvas 2D, Web Audio, no libraries, no network. The font (Jersey 25, OFL) is embedded.

The owner goes by "Boss". Talk to him in casual Indonesian (gw/lo) and keep it short. In-game text is English since 0.22 (short, casual). He is not reading code: explain what changed in the game, not in the source.

## Hard rules
- This game is separate from Star Colony / Starlode. Never touch that game, its repo or its docs from here.
- Read `docs/DESIGN.md` before changing gameplay. Things marked LOCKED were approved by Boss; do not change them unless he asks.
- Old saves must always load. When state changes, add a new `cNN` flag in `fresh()` and a migration in `use(o)`. Append new ore nodes at the END of a node list: saves store them by index.
- Save keys are `solcity_save_v1` and `solcity_lab_v1`. Every game on the same github.io address shares browser storage, so never use another prefix and never clear storage you do not own. The same goes for a service worker's caches.
- Hosted on GitHub Pages from `main`: a push goes live. `sw.js` keeps an offline copy; raise the number in `solcity-2` there only when its file list changes.
- When Boss says "jangan langsung dibuat ya", discuss only.

## Where things are in index.html
- `D`: all balance numbers. `D.ore[k]`: ores 0-7 and 16; the bar of ore k is 8+k. 4 = Charon Crystal, 5 = cracked wall.
- World generation is seeded: changing an early step moves everything after it. Add new terrain in the block that ends just before `DEEP`.
- `LV[0]` surface, `LV[1]`/`LV[2]` cave floors. `G` tiles: 0 ground, 1 rock, 2 snow, 3 object, 5 cliff face, 6 stairs. `H`: hilltop.
- `l.air` = walking distance to oxygen, `airR` = the same for the rover.
- `GOALS`: the goal line. Inserting a goal shifts indexes: update `goalPos()`, the names in `missions()`, and reset `S.goal` in the migration (it fast-forwards by itself).
- `BP`: the workshop's plans (silhouette, known, done). `bwant()`/`BWHY`: when a building is offered and why. `newsTick()`: the passing news card. `PAGE`: menus with a header strip.
- `opening`: the title film; `scn.k==='down'`: the landing of a new game. Both are skipped with `prefers-reduced-motion`, which the tests set (`reduced_motion='reduce'`).
- `RIG`/`rigT()`: the old drill on cave floor 1 and the pocket it opens (`S.rig`). Its 8 ore nodes exist only while open and must stay last in `LV[1].nodes`; load calls `rigT()` before restoring ore.
- Ore pictures: Frost and Meteor Iron are rows in `draw()`; the other six are packed strings pasted from `python3 tools/draw_ores.py`. `MOUTH` (where methane gas comes out) must match `CONES` there. `release()`/`gas`: the methane eruption.
- Ship and drone: packed in `ART` by `python3 tools/draw_ship.py index.html`. `SHIP` = door open on the ground, `SHIPF` = flying. `bot(flicker, eyes)` = the drone with its current drill and cargo; `tanks()` draws the engine and fuel windows.
- Base buildings: packed in `BASE` by `python3 tools/draw_base.py index.html`; `bnow(i)` = how a building looks right now.
- Mining effects: `oreFx(o,k,big)` and `sparks()`; drawn by `drawFx()`. `soon` = a card that waits for an effect.
- Poles, chests, key, hatch, stairs, cave exit, flare, broken rover, antenna: packed in `PROP` by `python3 tools/draw_props.py index.html`.
- Cave mouth, lamp and crew photo: packed in `GAPE` by `python3 tools/draw_cave.py index.html`. `lampOn()`, `caveAir()` (mist, wind, quieter music). `STORY` = note order; a new chest must be added there.
- Title logo: the images in `#title h1` are written by `python3 tools/draw_logo.py index.html`. `.s` = sun up and rocket lit, `.p` = text and button shown.
- No `stroke()` or `setLineDash()` in `draw()`: they stutter in Firefox. Use `ringPic`, `hosePic`, `dashPic`, `ray()`, `line()` (`tests/test_no_strokes.py` checks).
- `ways()`: the signs that point home (yellow ship), to the goal (purple flag, `goalPos()`) and to a lost drone part (red robot). `nudge` = arrows beside the astronaut; `wayTick()` decides when.
- `scene()`: scripted scenes (rover, antenna, gate, lift-off). `doing()`: the one context button.
- `window.__sol` exposes internals for tests and the bot.

## Before calling something done
1. `python3 tests/run_all.py`
2. For balance changes: `python3 tools/simulate.py '{"n":"a","near":1}'` and compare the minutes. The bot plays perfectly; people are slower.
3. Look at a phone-sized screenshot (390x760) of what changed.
4. Raise the version in the text "Prototype 0.x" and name it in the commit message ("Pluto prototype 0.x").
