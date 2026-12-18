---
title: "DIVIRUSH Game Spec"
project: DIVIRUSH
type: spec
status: draft
updated: 2026-12-17
sources: ["[[D-038 Division Words Episode]]", "[[Pre-Proposal - Division Duel (Final)]]", "[[Chapter 1 - Introduction (Unrevised)]]", "[[D-003 Gameplay Design]]", "[[D-007 Division Range and Level Length]]", "[[D-008 Episodes, Difficulty and Scoring]]", "[[D-010 Game Code Foundations]]", "[[D-011 Medium and Hard Wrong Answers]]", "[[D-012 Episode 3 Levels]]", "[[D-013 Episode 4 Levels and Missing-Number Items]]"]
tags: [divirush, design, spec]
---

# DIVIRUSH Game Spec

The single source of truth for what the game does. The game code and the manuscript chapters both follow this note. Values marked **OPEN** are not decided yet; do not invent them in code or text. Raise them with the researcher instead. Terms (Episode, Difficulty, Level, Star, Pass) follow [[CONTEXT]].

## Identity

| Item | Value | Source |
|---|---|---|
| Title | DIVIRUSH: An Adaptive Quick-Tap Educational Game for Enhancing Grade 4 Learner's Division Fact Recall | [[D-001 Official Title]] |
| Users | Grade 4 learners of Baluan Elementary School | Chapter 1 |
| Skill | Basic division fact recall | Chapter 1, pre-proposal |
| Players | Single-player | Pre-proposal |

## Platform

| Item | Value | Source |
|---|---|---|
| Engine | Godot 4.7, Compatibility renderer (OpenGL ES 3), for low-cost phones | Pre-proposal; renderer: [[D-016 Renderer for Low-Cost Phones]] |
| Language | GDScript | [[D-002 Programming Language]] |
| Output | Android APK (build setup: [[D-014 Android Build Setup]]) | Pre-proposal |
| Devices | Android phones and tablets, Android 10 or later | Chapter II; researcher, 2026-12-01 |
| Minimum hardware | 2 GB RAM, 150 MB free storage | Pre-proposal |
| Network | Fully offline once installed | Pre-proposal |
| Orientation | Portrait only, designed at 1080 × 1920 | [[D-009 Art Style and Music]] |

## Screens

Start-up menu → Main menu → Episode select → Difficulty select → Level select → Play → Level end. One main game screen is reused for every Level (pre-proposal). Episode 1, Division Words, has its own path: Episode select → Words select → Words screen ([[D-038 Division Words Episode]]).

- **Start-up menu:** the first screen when the app opens. It shows the DiviRush title and a "Tap to Start" prompt; tapping goes to the Main menu, or the first time to the Welcome screen ([[D-030 Profile, Nickname and New Bottom Bar]]).
- **Welcome** ([[D-030 Profile, Nickname and New Bottom Bar]]): shown once to a first-time player (and to a learner whose older save has no Nickname). Ana and Migo say hello; the learner types a Nickname (1 to 12 letters, numbers or spaces, with the tip "Use a nickname, not your full name.") and picks a Buddy (Ana, Migo or Both); Next stays off until a Nickname is typed, then opens the Main menu. The game never asks the learner's gender.
- **Profile** ([[D-030 Profile, Nickname and New Bottom Bar]]): opened from the pill at the top left of the Main menu (the Buddy's face and the Nickname). It shows the Buddy's face, the Nickname with a pencil to change it, "Your buddy" (Ana, Migo, Both), and the counts of Stars of 180, Trophies (26 since D-031, 29 since [[D-038 Division Words Episode]]) and Levels passed of 60. Kept only on the learner's phone; it is not an account. Since [[D-031 More Trophies, Trophy Art and Featured Trophy]] the learner can pick one earned Trophy as the Featured Trophy (or None); it shows on the Profile and small on the Profile pill.
- **Main menu:** four buttons ([[D-008 Episodes, Difficulty and Scoring]]):
  - **Play:** opens Episode select.
  - **How to Play:** a short screen explaining the rules: tap the correct bubble before the timer ends; 8 of 10 correct earns a Star and opens the next Level. Since [[D-032 Trophy Pages, Records Tiles and Picture Lessons]] it is seven picture lessons taught by the learner's Buddy (half size, talking in a speech bubble), turned with ◀ 1/7 ▶ (eight, ◀ 1/8 ▶, since [[D-039 Worked Solution After a Miss]]): read the division; tap the right bubble before time runs out; right and wrong; see how to solve it (the worked-solution card for 56 ÷ 8); Stars; the times-table trick; Easy, Medium and Hard; and "Try it!", one practice item (12 ÷ 3) with no timer, tried until right and never saved. The points rules are left out. The lessons open once by themselves after the Welcome screen.
  - **Settings:** Music on/off, Sound effects on/off, Vibration on/off, Vinculum on/off ([[D-037 Vinculum on Item Cards]]) and Show solution on/off ([[D-039 Worked Solution After a Miss]]). Vinculum and Show solution are on for a new player.
  - **Exit:** asks first with a "Leave DiviRush?" card (big green Stay, pink Exit); Exit saves and closes the app. Android Back on the Start-up menu shows the same card ([[D-021 Exit Confirmation]]). Since [[D-030 Profile, Nickname and New Bottom Bar]] Exit is the fourth button of the bottom bar.
- **Main menu look** ([[D-022 Main Menu Home Dashboard]], replacing most of [[D-017 Main Menu Look]]): a home dashboard on its own candy sky (pink to lavender, floating numbers and ÷ signs), with no title: a small floating ÷ logo, a "My progress" card (Stars of 180, Trophies of 12, Levels passed of 60), one big breathing Play button, a 2 × 2 grid of icon tiles (How to Play, Trophies, My Records, Settings), and a small Exit at the bottom. Since [[D-030 Profile, Nickname and New Bottom Bar]] (after [[D-025 Main Menu Play-First Layout]]) the Main menu has, top to bottom: the Profile pill at the top left, the Buddy mascot, one big breathing Play button, and a bottom bar with How to Play, Trophies, Settings and Exit; the count pills and My Records are gone from it.
- **Talking mascots** ([[D-024 Talking Student Mascots]]): Ana (a girl) and Migo (a boy), cartoon Filipino Grade 4 learners in school uniform, take turns at the top of the Main menu in place of the logo. The mascot's words are typed into a speech bubble while its mouth moves: a greeting, then changing hints from the learner's progress and division tips; tapping the mascot shows the next line. No voice. Since [[D-026 Full-Body Moving Mascots]] they are shown from head to toe (navy skirt or shorts, white socks, black shoes), breathe and sway gently, and wave hello when tapped. Since [[D-027 Bigger Mascots With More Moves]] they are about 780 pixels tall with a chunkier body, a backpack and a hair shine; they blink, swing their arms when idle, nod and lift their eyebrows while talking, and drop in with a bounce when the Main menu opens; the speech bubble floats above the head. Since [[D-028 Balanced Mascots With Five Fingers]] both are about 3.5 heads tall with the same build, and their hands have five fingers that open wide when waving. Since [[D-029 Refined Mascot Arms And Overhead Wave]] their arms are shaped and taper to clearer hands, and the wave lifts the hand above the head and swings it from the elbow.
- **Trophies** and **My Records** ([[D-023 Trophies and My Records]]): twelve Trophies for progress, accuracy and practice, shown on a Trophies screen (grey with their goal until earned) and announced by a banner on the Level end screen; My Records shows the learner's game records (Stars, Levels passed and played, correct answers, best streak, time played), not grades. Since [[D-030 Profile, Nickname and New Bottom Bar]] the Trophies screen has two tabs, Trophies and Records (the records, no longer a screen of their own). Tapping a Trophy opens its card: its name and goal, and "Earned on 24 Nov 2026" (the real day; "Earned before dates were kept" for Trophies from older saves), or for one not yet earned, how far along the learner is (for example "23 of 50 Stars"). Since [[D-031 More Trophies, Trophy Art and Featured Trophy]] there are 26 Trophies (29 since [[D-038 Division Words Episode]], with Word Starter, Word Expert and Perfect Words added at the end): the first 12, then Easy Explorer, Medium Master, Hard Master, Episode Star, Perfect Five, Perfect Twenty, Hard Perfect, Missing Number, Hundred Right, Five Hundred, Try Again, Three Days, Super Streak (30 right in a row across Levels) and Perfect Run (10 of 10 in all 5 Levels of a Difficulty). Each has its own picture in a ring coloured by group (gold progress, blue accuracy, green practice); one not yet earned shows its picture in grey with a small lock. Since [[D-032 Trophy Pages, Records Tiles and Picture Lessons]] the Trophies come 12 to a page, turned with ◀ 1/3 ▶ under the grid or a swipe, and the Records tab shows six colour tiles (Stars, Levels passed, Levels played, Right answers, Best streak, Time played) and one row per Episode in its world colour.

- **Division Words Episode** ([[D-038 Division Words Episode]], replacing where [[D-036 Division Words Questions in Episode 1]] put the Words Level): Episode 1 of five, shown first on Episode select as "Episode 1 · Division Words" with a tick and how many of its three Words Levels are passed (for example "2/3"). It opens a Words select screen with three cards, Words Easy, Words Medium and Words Hard. Words Easy is open at the start, Words Medium opens when Words Easy is passed, and Words Hard when Words Medium is passed; a passed card shows a tick. Each Words Level has 5 questions on the words of division (quotient, dividend, divisor, shared equally, equal groups), listed in [[Division Words Questions (Draft)]], asked in a shuffled order: Easy has 3 choices with a division on the card for the first three, Medium has 4 word choices, and Hard has 4 number choices found in a division on the card. There is no timer and there are no points. The answers are wide buttons; a wrong tap turns that button red and the right one green, then the next question comes. At the end the screen shows "4 of 5 right": 4 or 5 right passes, fewer shows "Try again!". After a pass a green button leads on: "Next Level" after Words Easy or Words Medium starts the next Words Level, and "Next Episode" after Words Hard opens Episode 2, Easy Facts. Under it are "Play again" and "Words" (back to Words select). A Words Level gives no Stars, is not one of the 60 Levels, and is not counted in the Records. It has three Trophies of its own: Word Starter (pass Words Easy), Word Expert (pass all three) and Perfect Words (5 of 5 in a Words Level). When the third Words Level is passed, a "Great job!" card asks "You know all the division words! Are you ready to solve divisions?": "I'm ready!" opens Episode 2, Easy Facts, and "Not yet" closes the card. The Words screens use the day sky and the music of Easy Facts. The best number right of each Words Level is saved (save layout version 6).

## Core loop

1. The learner picks an open Episode, Difficulty and Level.
2. An item appears (for example, 56 ÷ 8) with answer bubbles: one correct answer and the rest wrong. With the Vinculum switch on, the item is drawn as long division: 8 on the left, 56 under the bar, and a blue "?" on top, which turns green or pink after the answer ([[D-037 Vinculum on Item Cards]]). With it off, the card shows "56 ÷ 8" with "= ?" under it. The Words Level divisions and the How to Play pictures follow the same switch; the Level cards' short labels (for example "÷2") keep ÷.
3. A countdown timer runs for the item.
4. The learner taps one bubble before the timer ends.
5. The game shows feedback at once, and the running score updates. A wrong tap turns that bubble red and the correct bubble green, so the learner sees the right answer (as built in the game and taught in How to Play, [[D-032 Trophy Pages, Records Tiles and Picture Lessons]]). A time-out counts as wrong and briefly shows the correct answer. After a wrong tap or a time-out, with Show solution on, a "How to solve it" card takes the bubbles' place until the learner taps Next ([[D-039 Worked Solution After a Miss]]). The card is as wide as the item card and fills the space under it (the gap, the bubbles and the "Tap the right bubble!" line), with the title at the top, the big green Next button at the bottom and the steps centred between them. An item that hides the quotient shows the notebook steps inside the long division sign: the quotient on top, the product under the dividend with a − sign, a line and 0 (56 ÷ 8: − 56, then 0), with "8 × 7 = 56" and "So 56 ÷ 8 = 7" under it on a pale blue strip; with the Vinculum off the steps are bigger text lines on the strip ("8 × 7 = 56", "56 − 56 = 0"). The How to Play lesson shows the same card at a smaller size. A missing-number item shows the multiplication that finds the box ("8 × 7 = 56", "So ☐ = 8"). The time spent on the card is not counted in the Level's time, and it changes no points, Stars, Records or Trophies. The Words Levels have no worked solution.
6. The next item appears, until 10 items are done.
7. The Level end screen shows the Stars, score and time, and saves the best of each on the device.
8. Passing the Level (at least one Star) opens the next one. Any open Level can be replayed.

If the learner leaves the app during a Level (a call, the Home button), the Level pauses and the timer keeps its time. On return a "Paused" card covers the item, with three choices: Resume (the item comes back with its time left), Restart (the Level starts again from item 1) and Levels (back to Level select). Restart and Levels save nothing from the stopped play ([[D-015 Pause When the App Leaves the Screen]]). Since [[D-040 Pause Button in Levels]], every Level (the Words Levels too) has a Pause button with two bars in the Back button's place, and Android Back pauses as well, so there is no Back during a Level. The Paused card has four buttons with icons: Resume (play arrow), Restart (round arrow), Levels (four small cards) and Settings (gear). Settings shows the same switches as the Settings screen on the card, with a Back button, so the learner never leaves the Level; a new Vinculum choice redraws the item at once. On a Words Level, Levels goes to Words select, and at the end Back takes the Pause button's place again.

## Episodes

Five Episodes ([[D-038 Division Words Episode]]). Episode 1, Division Words, has one Words Level for each Difficulty (see Screens). Episodes 2 to 5 are the fact Episodes, each with three Difficulties (Easy, Medium, Hard) of five Levels: 15 Levels per Episode, 60 in total ([[D-008 Episodes, Difficulty and Scoring]]). Inside the game and the save file the fact Episodes keep the numbers 1 to 4; only the number shown on screen is one more.

| Episode | Facts |
|---|---|
| 1 Division Words | The words quotient, dividend and divisor; sharing equally and equal groups |
| 2 Easy Facts | ÷1, ÷2, ÷5, ÷10 |
| 3 Middle Facts | ÷3, ÷4 |
| 4 Hard Facts | ÷6, ÷7, ÷8, ÷9 |
| 5 Fact Families | All ÷1–÷10, plus missing-number items (56 ÷ ☐ = 7, ☐ ÷ 8 = 7) |

## Difficulty

| | Easy | Medium | Hard |
|---|---|---|---|
| Answer bubbles | 3 | 4 | 4 |
| Wrong answers | Far from the correct answer | Near | Near and look-alike, from neighbouring facts |
| Timer per item | 15 s | 10 s | 7 s |

Timer values are starting values, to be tuned in the tryout.

Wrong-answer rules ([[D-010 Game Code Foundations]], [[D-011 Medium and Hard Wrong Answers]]). All wrong answers are inside 1–20, all different, and never the correct answer.

- **Easy (2 wrong answers):** at least 3 away from the correct answer.
- **Medium (3 wrong answers):** closest first: the numbers 1 away, then 2 away, then 3 away, picked at random when a step has more numbers than places left. Example: 35 ÷ 5 = 7 → 6, 8, and 5 or 9.
- **Hard (3 wrong answers):** first the answer of the swapped fact in the same fact family (35 ÷ 7 = 5, so the divisor), then answer −1 and +1 (the facts just before and after in the same table). Example: 35 ÷ 5 = 7 → 5, 6, 8.
- **Too few:** when a fact has too few such numbers (25 ÷ 5 = 5, answer 1), the nearest unused numbers fill the missing places, so every item still has its wrong answers.

Missing-number items in Episode 5 ([[D-013 Episode 4 Levels and Missing-Number Items]]):

- **Hidden divisor** (56 ÷ ☐ = 7, answer 8): the same rules as above, inside 1–20; the fact-family partner is the quotient. Example: Hard → 7, 9, and 6 or 10.
- **Hidden dividend** (☐ ÷ 8 = 7, answer 56): wrong answers are multiples of the divisor, inside 1–100, all different, never the answer. Easy (2): at least 3 multiples away. Medium (3): nearest multiples first (48, 64, and 40 or 72). Hard (3): the neighbouring facts (divisor − 1) × quotient and (divisor + 1) × quotient, then divisor × (quotient − 1) or divisor × (quotient + 1) (49, 63, and 48 or 64). Too few: the next nearest unused multiples of the divisor fill the places (☐ ÷ 10 = 10 → 90, 80, 70).

## Stars and unlocking

| Stars | Correct out of 10 |
|---|---|
| 0 (not passed) | 0–7 |
| 1 | 8 |
| 2 | 9 |
| 3 | 10 |

- At the start only Episode 1, Division Words → Words Easy is open. Words Medium opens when Words Easy is passed, and Words Hard when Words Medium is passed.
- Passing all three Words Levels opens Episode 2 → Easy → Level 1. An older save that already played Episode 2 keeps it open ([[D-038 Division Words Episode]]).
- Passing a Level opens the next Level in the same Difficulty.
- Passing Easy Level 5 opens that Episode's Medium; passing Medium Level 5 opens its Hard.
- Passing a fact Episode's Easy Level 5 also opens the next Episode's Easy.

## Items

- Items come from an expandable list, so new items can be added without changing the game's code (pre-proposal).
- Each item stores the dividend, divisor, correct answer and its wrong answers, and which number is hidden (the quotient, or the divisor or dividend in Episode 5).
- **Division range:** divisors 1–10 and quotients 1–10; every dividend is 100 or less and divides evenly ([[D-007 Division Range and Level Length]]).
- **Items per Level:** 10.
- **Items in each Level:** Levels 1–4 each use one divisor of the Episode with its 10 facts; Level 5 is a mixed review of 10 facts from all the Episode's divisors. Episode 2: Level 1 = ÷1, Level 2 = ÷2, Level 3 = ÷5, Level 4 = ÷10, Level 5 = mixed ([[D-010 Game Code Foundations]]). Episode 3 has only two divisors, so it uses: Level 1 = ÷3, Level 2 = ÷4, Level 3 = ÷3 and ÷4 with answers 1–5, Level 4 = ÷3 and ÷4 with answers 6–10, Level 5 = mixed review of 5 ÷3 and 5 ÷4 facts ([[D-011 Medium and Hard Wrong Answers]]). Episode 4: Level 1 = ÷6, Level 2 = ÷7, Level 3 = ÷8, Level 4 = ÷9, Level 5 = mixed review of 2 ÷6, 3 ÷7, 3 ÷8 and 2 ÷9 facts ([[D-012 Episode 3 Levels]]). Episode 5 hides one kind of number per Level, each Level with one fact from every table ÷1–÷10 and no fact repeated across its Levels: Level 1 = missing quotient, Level 2 = missing divisor, Level 3 = missing dividend, Level 4 = 5 missing divisor and 5 missing dividend, Level 5 = 2 missing quotient, 4 missing divisor and 4 missing dividend ([[D-013 Episode 4 Levels and Missing-Number Items]]). The item order is shuffled each play.
- **Data file format:** Godot Resource (`.tres`), one item bank per Episode ([[D-010 Game Code Foundations]]).

## Scoring and saving

- 10 points per correct answer, plus 1 point for each whole second left on the timer.
- +5 streak bonus for each correct answer after three correct in a row: the 4th correct answer in a row is the first to earn it ([[D-010 Game Code Foundations]]).
- 0 points for a wrong answer or time-out; points never go down.
- Stars count accuracy only.
- Each Level saves its best Stars, best score and best time on the device only. There is no cloud save (pre-proposal).
- **Best time:** the shortest total time to finish all 10 items, kept only from plays that pass ([[D-010 Game Code Foundations]]).
- **Save file:** Godot `ConfigFile` at `user://save.cfg`, holding the Settings switches and each Level's bests ([[D-010 Game Code Foundations]]).

## Look, sound and controls

- Simple 2D bubble-style graphics; one-tap controls (pre-proposal).
- **Art style:** flat cartoon: bright colours, rounded shapes, thick dark outlines, big readable numbers ([[D-009 Art Style and Music]]). Assets are SVG plus PNG sprite sheets on a fixed grid, editable in Piskel or Clip Studio Paint EX.
- **Music:** free CC0 recordings, one for each area of the game and one for each Episode during play, so the music does not repeat ([[D-018 Background Music]], [[D-020 Music and Backgrounds by Area and Episode]]): "Happy Clappy Loop" (piano) in the Main menu area, "Home" on the selection screens, and during play "Picnic" (Episode 2, and the Words screen of Episode 1), "Happy Vibes" (Episode 3), "Cozy Puzzle In-Game 2" (Episode 4) and "Activity" (Episode 5); a short saxophone win jingle by Kenney on a passed Level. Music has its own on/off switch in Settings.
- **Lively screens:** floating background shapes, bouncing buttons and animated stars, so the game is not boring. Each area and each Episode has its own sky ([[D-020 Music and Backgrounds by Area and Episode]]): blue with bubbles in the Main menu area; teal with stars and ÷ signs on the Episode and Difficulty select screens; and an Episode world on Level select, Play and Level end: day sky with a sun (Episode 2, and the Words screen of Episode 1), green meadow with leaves and hills (Episode 3), sunset with sparkles (Episode 4), and night with twinkling stars and a moon (Episode 5).
- Bubbles pop when tapped: green with a sparkle for correct, red with a shake for wrong.
- The timer bar turns green → yellow → red.
- A streak counter ("×3 Streak!").
- Stars fill in one by one at Level end, with a "New best!" tag.
- Sound effects for the button tap, correct, wrong, time-up, the Star reveal and the bubble pop: recorded CC0 sounds from Kenney's Interface Sounds ([[D-019 Sound Effects]]); they have their own on/off switch in Settings.
- Vibration on a wrong answer, where the device supports it; it can be turned off in Settings.

## Out of scope

No storyline, chapters or mini-games; no multiplayer or online play; no accounts, companion website or teacher/admin dashboard; no cloud save; no iOS or desktop builds; no word problems or other math operations. Source: pre-proposal limitations. Also out: division with remainders, long division, fractions and decimals ([[D-007 Division Range and Level Length]]).

## Open items

- Timer values are still to be tuned in the tryout.
- Revision settled and built on 2026-12-17: a Pause button in every Level, with Resume, Restart, Levels and Settings on the Paused card ([[D-040 Pause Button in Levels]]).
- Revision settled and built on 2026-12-17: a worked solution after a miss, with a Show solution switch and a new How to Play lesson ([[D-039 Worked Solution After a Miss]]).
- Revision settled and built on 2026-12-17: the Words Levels moved to a Division Words Episode of their own, Episode 1, with three Words Trophies and an "Are you ready?" card ([[D-038 Division Words Episode]]).
- Revision settled and built on 2026-12-17: a Words Level of 5 untimed questions on the words of division before Level 1 in each Episode 1 Difficulty ([[D-036 Division Words Questions in Episode 1]]).
- Revisions settled and built on 2026-11-22: a Level pauses when the app leaves the screen, with a "Paused" card and the time kept ([[D-015 Pause When the App Leaves the Screen]]); the game uses the Compatibility renderer ([[D-016 Renderer for Low-Cost Phones]]).
- Revision settled and built on 2026-11-23: a livelier, lined-up Main menu ([[D-017 Main Menu Look]]).
- Revision settled and built on 2026-11-23: CC0 recorded music in place of the code-made music ([[D-018 Background Music]]). The researcher should listen to the win jingle and may pick another Kenney tune.
- Revision settled and built on 2026-11-23: recorded CC0 sound effects in place of the code-made beeps ([[D-019 Sound Effects]]). The researcher should listen and may swap any of the six.
- Revision settled and built on 2026-11-24: Trophy pages of 12 with arrows, colour tiles for the Records, and How to Play as picture lessons taught by the Buddy ([[D-032 Trophy Pages, Records Tiles and Picture Lessons]]).
- Revision settled and built on 2026-11-24: 14 more Trophies (26 in all), each with its own picture, and a Featured Trophy on the Profile ([[D-031 More Trophies, Trophy Art and Featured Trophy]]).
- Revision settled and built on 2026-11-24: a first-time Welcome screen with a Nickname and a Buddy choice, a Profile at the top left of the Main menu, Trophies with a Records tab and tappable Trophy cards with their dates, and a bottom bar of How to Play, Trophies, Settings and Exit ([[D-030 Profile, Nickname and New Bottom Bar]]).
- Revision settled and built on 2026-11-24: shaped mascot arms with clearer hands, redrawn uniforms, and an overhead wave from the elbow ([[D-029 Refined Mascot Arms And Overhead Wave]]).
- Revision settled and built on 2026-11-24: balanced mascots, about 3.5 heads tall, with five-finger hands ([[D-028 Balanced Mascots With Five Fingers]]).
- Revision settled and built on 2026-11-23: bigger, sturdier mascots that blink, nod, swing their arms and drop in with a bounce ([[D-027 Bigger Mascots With More Moves]]).
- Revision settled and built on 2026-11-23: the mascots are shown full body in school uniform, breathe and sway when idle, and wave hello when tapped ([[D-026 Full-Body Moving Mascots]]).
- Revision settled and built on 2026-11-23: a cleaner, play-first Main menu layout with a bottom bar, where the mascot talks only when tapped ([[D-025 Main Menu Play-First Layout]]).
- Revision settled and built on 2026-11-23: talking student mascots on a neater Main menu ([[D-024 Talking Student Mascots]]).
- Revisions settled and built on 2026-11-23: the Main menu home dashboard ([[D-022 Main Menu Home Dashboard]]) and Trophies and My Records ([[D-023 Trophies and My Records]]).
- Revisions settled and built on 2026-11-23: a different music track and background for each area of the game and for each Episode during play ([[D-020 Music and Backgrounds by Area and Episode]]), and a "Leave DiviRush?" card before the game closes ([[D-021 Exit Confirmation]]).

The data file format was settled in [[D-010 Game Code Foundations]], the Medium and Hard wrong answers and the Episode 2 Levels in [[D-011 Medium and Hard Wrong Answers]], the Episode 3 Levels in [[D-012 Episode 3 Levels]], and the Episode 4 Levels and missing-number wrong answers in [[D-013 Episode 4 Levels and Missing-Number Items]], on 2026-11-22.
