# Routing & guide-writing patterns (learned from RXP free guides + paid dump; our own wording)

Stats from paid speedrun guides (73 leveling guides, 8368 steps): median 110 steps/guide;
~22% of steps use `#completewith` (background objectives while walking); 11% `#optional`;
~1.5 hearthstones and ~5.5 flights per zone-guide; explicit grind steps rare (0.6/guide).
Step mix: most steps are pure movement/kill; accept+turnin bundled at the same NPC.

## Pathing rules we apply
1. Hub sweep: arrive at a hub, turn in everything, accept everything you'll do in this loop,
   then do objectives in a loop that ends back at the hub (or at the next hub). Never walk past
   a quest giver/objective you'll need later in the same zone.
2. Background objectives: when a kill/collect objective lives along the route, open it with
   `#completewith <label of the step where it must be done>` so the player picks it up while
   walking; close it later with a normal step at the densest spawn.
3. Turn-in order: chain quests whose next part is at the same NPC are turned in and re-accepted
   immediately; follow-ups that unlock in the same area are done in the same loop.
4. Zone revisits are fine and planned: leave quests whose mobs are too high for us, come back
   once 3+ levels above them (the paid route splits zones into I/II visits too). Abandon
   quests explicitly (`.abandon`) when we will not return, to keep log < 40.
5. Hearthstone: set it to the hub you will come back to after a far objective
   (`.home`), use it to skip the walk back (`.hs`). Pick up flight paths as you pass (`.fp`).
6. Class training visits are bundled with city trips (`.trainer`), every 2 levels when cheap.
7. Breadcrumb quests: accept them only if they actually route us somewhere we go anyway.
8. Chains that gate later content (e.g. Westfall -> Deadmines line, Missing Diplomat,
   Seeking Kalimdor? etc) must be started early even if low XP; note gating in step text.

## Safety rules (ours, beyond the speedrun guides)
- Target: objective mobs AND mobs within ~6% map radius of the objective <= player - 3
  (from player level ~8; before that, mobs <= player level).
- Elite or group quests: `#optional`, text "Skip unless grouped", sim `--sim skip`.
- No dungeon quests (incl. Forever-new instances).
- Add a `+` warning line when the path crosses a higher-level area (e.g. Westfall->Duskwood
  road, Redridge->Burning Steppes border, Barrens Southfury/Crossroads raids).
- World buff: route turn-ins through Goldshire/Sentinel Hill/Lakeshire (A) and Razor Hill/
  Crossroads (H); optional tip step: "If Rend's head is announced, wait in town for the buff".

## RXP syntax we use
step / step << Race Class / #completewith <label> / #label <name> / #optional / #sticky
.goto <uiMap>,<x>,<y>[,<radius>,0]  .accept <id> >> Accept <name>  .turnin <id> >> Turn in <name>
.complete <id>,<objIndex>  .mob <name>  .target <npc>  .hs  .home  .fp <name>  .fly <dest>
.xp <N> >> Grind to N  (use as safety gate before dangerous areas: "Be level N before ...")
.zone <zone> >> Travel to ...   .trainer >> Train your class spells
`>>` lines are player-facing text; color codes optional (|cRXP_ENEMY_..|r etc.).
Guide header: #forever #version #group #subgroup #name #next #defaultfor <Race> #disabledungeons
and `<< Alliance` / `<< Horde`.
