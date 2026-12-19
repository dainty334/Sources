---
title: "DIVIRUSH Progress Log"
project: DIVIRUSH
status: reference
tags: [divirush, log]
---

# DIVIRUSH Progress Log

Newest entry first. Each entry records what was done, what was decided, and what is still open.

## 2026-12-20 — Chapter IV ticket T9: testing

- Added Testing to [[Chapter IV - Draft]] after Development: the 31 GUT test files are grouped into six unit test groups (Table 21, 16 files, 153 tests) and five integration test groups (Table 22, 15 files, 115 tests).
- The tests were run again on 2026-12-20: 268 of 268 passed, with 13,533 checks. The test files keep the old episode numbers in their names (for example `test_episode_two.gd` is Episode 3, Middle Facts); the chapter uses the game's episode numbers.
- Added bitwes (n.d.), the GUT source of Chapter III, to [[Chapter IV - References]].

## 2026-12-20 — Chapter IV ticket T8: development and deployment

- Added Development to [[Chapter IV - Draft]] after Design: the software and hardware refer to Chapter III and Table 1, Table 20 gives the program specification by folder (autoloads, screens, rules, user interface parts, data types, item bank, assets and tests), the programming environment states the Godot front end and that there is no back end, and Figure 41 is the deployment diagram.
- The game's art is drawn by `tools/build_art.gd`, not in Piskel or Clip Studio Paint, which can only edit the sprite sheets. Chapter IV says so; [[Open Questions]] item 8 asks whether Chapter III changes to match.

## 2026-12-20 — Chapter IV ticket T7: design

- Added Design to [[Chapter IV - Draft]] after Risk Assessment: 15 forms (Figures 20 to 34) and 5 reports (Figures 35 to 39) as screenshots from the game's `docs/screenshots` of 17 Dec 2026, each with a short explanation checked against the screen.
- Data Design has an entity relationship diagram of `user://save.cfg` (Figure 40) and a data dictionary of its sections and keys (Table 19), taken from `save_store.gd`, `records.gd` and `profile.gd`.
- System Architecture states that no network model or topology applies, because the game is offline and asks for no internet permission, and describes its security: private app storage, no accounts, and only a nickname.
- The screenshots are copied into `attachments/` as `chapter-iv-screen01` to `chapter-iv-screen20`; they must be taken again if the screens change.

## 2026-12-20 — Chapter IV ticket T6: risk assessment

- Added Risk Assessment/Analysis to [[Chapter IV - Draft]] after Object Modeling: Table 18 lists ten risks with their category, probability, impact and RMMM, in the sample's layout and legend.
- The risks come from the game's behaviour: the save file in the app's private folder, the pause and save when the app leaves the screen, no internet permission, the 65 MB APK and the Android 7.0 floor, the item tests, and one profile per phone.
- The probabilities are estimates; [[Open Questions]] item 7 asks the researcher to confirm them.

## 2026-12-19 — Chapter IV ticket T5: object modeling

- Added Object Modeling to [[Chapter IV - Draft]] after Requirements Modeling: a use case diagram (Figure 12), a class diagram of the game's main GDScript classes (Figure 13), sequence diagrams of starting the game, a fact level and a Words level (Figures 14 to 16), and activity diagrams of the whole game, a fact level and a Words level (Figures 17 to 19).
- Every class, function and message was taken from the game's scripts; Scoring and WrongAnswers are left out of the class diagram, and the Paused card is left out of the activity diagrams.
- `tools/build-chapter-iv-figures.py` now draws the UML shapes and writes each figure as a `.png` and an editable `.drawio`.

## 2026-12-19 — Chapter IV ticket T4: requirements modeling

- Added Requirements Modeling to [[Chapter IV - Draft]]: one input, process, output, performance and controls table for each of 16 screens and cards (Tables 2 to 17), in the order of the functional decomposition diagram.
- Each row was taken from [[Game Spec]] and checked against the screen scripts in the game (for example the locked-episode hints, the Settings Done button, the trophy page swipe and the Level Select labels).
- In the draft, Requirements Modeling sits after Technical Feasibility; Schedule and Economic Feasibility (ticket T11) go between them when their facts arrive.

## 2026-12-19 — Chapter IV ticket T3: technical feasibility

- Added Technical Feasibility to [[Chapter IV - Draft]]: Compatibility Checking with Table 1 (development computer and target devices, from Chapter III) and Relevance of the Technologies.
- Facts checked for it on 2026-12-19: all 268 GUT tests passed on the development computer; the APK of 2026-12-17 is about 65 MB and holds both 32-bit and 64-bit Arm builds; it installs from Android 7.0, so the Android 10 target is within range. The text says that a check on the learners' own devices will happen in the tryout (Sprint 6).
- Added the four Godot pages that Chapter III already cites to [[Chapter IV - References]], with the same letters.

## 2026-12-19 — Chapter IV ticket T2: fishbone and functional decomposition

- Added the Requirements Specification and Operational Feasibility openings to [[Chapter IV - Draft]], with the Fishbone Diagram (Figure 10) and the Functional Decomposition Diagram (Figure 11) and their explanations.
- The fishbone has one problem, slow recall of basic division facts, and seven causes under Method, Materials, People and Environment, each taken from the Chapter I evidence. A cause about home devices was left out because no evidence shows how they are used.
- The functional decomposition follows the Game Spec screens: Start-up Menu, Profile, Play (Division Words and the four fact episodes), How to Play, Trophies, Settings and Exit.
- `tools/build-chapter-iv-figures.py` now also draws fishbone and tree figures.

## 2026-12-19 — Chapter IV ticket T1: opening and Agile

- Started [[Chapter IV - Draft]] with the chapter opening, the Agile method, the five steps of each sprint, and the six sprints from the game's git history (Sprint 6, the tryout, uses "will").
- Added [[Chapter IV - References]] with the Agile Manifesto (Beck et al., 2001) and the Scrum Guide (Schwaber & Sutherland, 2020); both pages were opened on 2026-12-19.
- Drew Figure 9, the Agile sprint cycle, with the new `tools/build-chapter-iv-figures.py` (`.png` and `.drawio`). Figure numbers continue from Chapter III and are final only when the manuscript is assembled.
- For the researcher to check: the sprint names and the description of the five steps.

## 2026-12-19 — Chapter IV sample and choices

- Saved the researcher's sample Chapter IV (another capstone, 42 pages) word for word as [[Chapter IV - Sample]], with its Word file beside it in `Guidelines/`.
- Settled [[D-041 Chapter IV Method and Layout]]: Agile, object modeling, and the full BSIT outline in the sample's style. One whole Grade 4 section of at least 40 learners will play; the survey count will be the actual number recorded.
- Wrote [[Chapter IV - Spec]]: 27 sections in outline order, 20 ready to write from the game and 7 waiting for the researcher's facts, the 6 sprints from the game's git history, and 13 tickets.
- Still open: the total Grade 4 learners, which section, the school profile and organizational chart, the Gantt chart dates, the costs, and the test plan survey.

## 2026-12-19 — Full check of Chapter III

- Checked [[Chapter III - Draft]] against the game code, [[Game Spec]], [[Chapter III - Portable Rules and Creation Guide]] and [[Chapter III - References]]. The versions, renderer, export architectures, rules, structure and all 14 citations match.
- The chapter said the item bank holds the Division Words questions, but the game keeps them in `scripts/rules/words_questions.gd`. The researcher chose to change the chapter: only the division items are in the item bank, and the GDScript paragraph now names the 15 Words questions.
- Also fixed: the Technicality section names the worked solution, the Paused card of a Words level returns to Words Select, and the long Part 3 and Part 4 paragraphs are split.
- Built `Manuscript/LAMBERTO - CHAPTER 3 - TECHNICAL BACKGROUND (2026-12-19 v3).docx` (17 pages). Still open: the Android version gap (open decision 3) and whether Chapter III needs its own bibliography.

## 2026-12-19 — Trophy banner and Words trophies in Chapter III

- Checked every trophy statement in [[Chapter III - Draft]] against the game: 29 trophies, the three Words trophies, the Featured Trophy, and trophies saved after every play all match.
- Added two points that were missing. Part 3 now says a Words level saves its trophies at once and shows them on a banner. Part 5 now says the Level End screen announces a new trophy on a banner. Figure 8 (`chapter-iii-flowchart-img05`) now reads "Show Level End and any new trophy"; the other four flowcharts are unchanged.
- Built `Manuscript/LAMBERTO - CHAPTER 3 - TECHNICAL BACKGROUND (2026-12-19 v2).docx`.

## 2026-12-19 — Trophies in Chapter I objective 3

- Chapter I specific objective 3 now names the 29 trophies for progress, accuracy, and practice among the game elements. New note [[Chapter 1 - Introduction (Revised Draft 2026-12-19)]] and Word file `Manuscript/LAMBERTO - CHAPTER 1 - INTRODUCTION (2026-12-19).docx`, a copy of the 2026-12-18 Word file with only this change.
- Settled the open question on trophies in Chapter I ([[Open Questions]], [[Chapter III - Review Notes]]).
- Chapter II theme 3 now names the trophies too. They are compared with the badges that Plass et al. (2015) described, so they mark progress and do not decide a pass. New note [[Chapter II Draft 2026-12-19]] and Word file `Manuscript/LAMBERTO - CHAPTER 2 - REVIEW OF RELATED LITERATURE (2026-12-19).docx`, a copy of the 2026-12-18 Word file with only this change. No source was added.

## 2026-12-19 — Chapter III matched to the game again

- [[Chapter III - Draft]] Part 1 now says How to Play has eight picture lessons, not seven ([[D-039 Worked Solution After a Miss]]). Part 4 now says a missing divisor or dividend shows only the multiplication in the worked solution, as [[Game Spec]] says.
- Built `Manuscript/LAMBERTO - CHAPTER 3 - TECHNICAL BACKGROUND (2026-12-19).docx` with `tools/build-docx.js --chapter-iii` (16 pages). The flowcharts were already correct.

## 2026-12-18 — Chapters I and II checked against the game and fixed

- Checked `LAMBERTO - CHAPTER 1 - INTRODUCTION (2026-12-17).docx` and `LAMBERTO -CHAPTER 2-FINAL.docx` against [[Game Spec]], the game code, [[Guidelines - Writing Chapters 1-3]], [[Writing Rules]], [[Chapter II Writing Rules]], [[Chapter II RRL Submission Requirements]], grammar and citations.
- Made fixed copies and saved them as new notes. Chapter I is [[Chapter 1 - Introduction (Revised Draft 2026-12-18)]], with the Word file `LAMBERTO - CHAPTER 1 - INTRODUCTION (2026-12-18).docx`. Chapter II is [[Chapter II Draft 2026-12-18]], with the Word file `LAMBERTO - CHAPTER 2 - REVIEW OF RELATED LITERATURE (2026-12-18).docx`. The Word copies keep the original formatting. Each note's callout lists its changes.
- Chapter I: the BIBLIOGRAPHY is back (six sources), the MATATAG citation in Scope is back, Scope has Pause, platform, offline and time-frame bullets, the worked-solution text matches [[D-039 Worked Solution After a Miss]], and the long paragraphs and objectives are split.
- Chapter II: five episodes instead of four ([[D-038 Division Words Episode]]), the worked solution in the theory, theme 4, the project comparison and the Synthesis, the Words levels in theme 3, the full Synthesis heading, and three wording fixes.
- The Hit the Button source note now gives the Google Play URL that Chapter II cites, so `tools/check-vault.js` passes.
- Word opens both copies: Chapter I has 15 pages and Chapter II has 20, the bibliography included.

## 2026-12-17 — Division words questions planned

- Saved the researcher's 15 division-words questions in [[Division Words Questions (Draft)]], checked them against the vault and wrote a beginner-friendly set of 5 Easy, 5 Medium and 5 Hard questions.
- Decided [[D-036 Division Words Questions in Episode 1]]: one untimed Words Level of 5 questions at the start of each Episode 1 Difficulty. It opens with Level 1, passes at 4 of 5 with a tick, gives no Stars and is not counted in the Records or Trophies. Questions on remainders and word problems are dropped as out of scope.
- Built the same day in the game repo: a green "Words" card before Level 1 on Episode 1's Level select, and a Words screen with wide answer buttons, no timer, and an end that shows "4 of 5 right" with a tick. Only the pass is saved (save layout version 5). 231 automatic tests pass, the APK was rebuilt, and screenshots 39–43 were added (07 now shows the Words card).
- Updated [[Game Spec]], [[CONTEXT]] (new term Words Level), [[Chapter III - Draft]] Part 3 and its flowchart (`chapter-iii-flowchart-img03`), and made new dated Word files: `Manuscript/LAMBERTO - CHAPTER 1 - INTRODUCTION (2026-12-17).docx` (objective 3 and a Scope bullet) and `Manuscript/LAMBERTO - CHAPTER 3 - TECHNICAL BACKGROUND (2026-12-17).docx`.
- Vinculum ([[D-037 Vinculum on Item Cards]]): item cards now draw long division (divisor, joined curve and bar, dividend under it, answer on top), with a Vinculum switch in Settings that is on for a new player. Built in the game with 239 passing tests, the APK rebuilt, and screenshots taken again plus 44 (Settings, Vinculum off) and 45 (the ÷ look). [[Game Spec]] and [[Chapter III - Draft]] (Settings sentence) updated, and the Chapter III Word file of this date built again.
- Division Words Episode ([[D-038 Division Words Episode]]): the Words card left Level select. The Words Levels are now Episode 1, Division Words, with a Words select screen (Easy open, then Medium, then Hard), three new Trophies (Word Starter, Word Expert, Perfect Words; 29 in all) and a "Great job! Are you ready to solve divisions?" card after the third pass. Easy Facts, now shown as Episode 2, opens after all three Words Levels; an older save that played it keeps it open. The fact Episodes keep the numbers 1 to 4 inside the game and the save, shown as 2 to 5. Save layout version 6 keeps the best number right. 247 tests pass, the screenshots were taken again (new 42_words_select and 46_words_ready) and the APK was built again. Updated [[Game Spec]], [[CONTEXT]], [[Chapter III - Draft]] Part 3 with its flowchart, and both 2026-12-17 Word files.
- Words screen follow-ups: a roomier layout (taller card, bigger division, answers lower down), and a "Next Level" or "Next Episode" button at the end of a passed Words Level. 250 tests pass; new screenshot 47_words_next_episode.
- Bigger worked-solution card ([[D-039 Worked Solution After a Miss]], revision): the "How to solve it" card is as wide as the item card and fills the bubbles' space, with the title at the top, Next at the bottom, the long division drawing bigger, and the times-table lines under it on a pale blue strip. 268 tests pass; screenshots 48 and 49 retaken, new screenshot 52_how_to_play_solution.
- Pause button ([[D-040 Pause Button in Levels]]): the Back button in every Level (Words Levels too) is now a Pause button, and Android Back pauses too. The Paused card has Resume, Restart, Levels and Settings with icons (new pause, restart and Levels icons; the icon sheet is now 20 frames); Settings shows the switches on the card. 267 tests pass; new screenshots 50_play_pause_settings and 51_words_paused; flowchart Part 4 updated.
- Worked solution ([[D-039 Worked Solution After a Miss]]): after a wrong tap or a time-out, a "How to solve it" card shows the notebook steps (8 × 7 = 56, then 56 − 56 = 0 under the long division sign) until Next is tapped, with a Show solution switch in Settings and an eighth How to Play lesson. 260 tests pass; new screenshots 48_play_solution and 49_play_solution_text; flowchart Part 4 has the new step.
- Open: try the Division Words Episode and the vinculum on a phone with Grade 4 learners; check the new Word files in Word, since the Chapter III file was built again from the note.

## 2026-12-08 — Chapter III drafted

- Saved the researcher's rules as [[Chapter III - Portable Rules and Creation Guide]] and wrote [[Chapter III - Draft]], [[Chapter III - References]] and [[Chapter III - Review Notes]].
- Drew five flowcharts with `tools/build-flowcharts.py`. Each is in `attachments/` as a picture and as an editable `.drawio` file (`chapter-iii-flowchart-img01` to `img05`).
- Built `Manuscript/LAMBERTO - CHAPTER 3 - TECHNICAL BACKGROUND (2026-12-08).docx` (15 pages). `tools/build-docx.js` now places pictures and has a `--chapter-iii` option.
- Added the Welcome, Profile, Trophies and Settings screens to a dated copy of Chapter I, `Manuscript/LAMBERTO - CHAPTER 1 - INTRODUCTION (2026-12-08).docx`, and removed its blank last page.
- Decided that the manuscript and the game follow each other: [[D-035 Manuscript and Game Follow Each Other]].
- Checked the flowcharts against the game code and added the Back route of the Paused card to Part 4. The newest Word file is `Manuscript/LAMBERTO - CHAPTER 3 - TECHNICAL BACKGROUND (2026-12-08 v2).docx`.
- Open: the points in [[Chapter III - Review Notes]]. Nothing is committed.

## 2026-12-01 — Chapter II related projects replaced

- Rewrote the Chapter II Word file in plain words: `Manuscript/LAMBERTO -CHAPTER 2- REVIEW OF RELATED LITERATURE (plain words).docx`, later saved by the researcher as `LAMBERTO -CHAPTER 2- REVIEW OF RELATED LITERATURE-.docx`.
- At the researcher's request, replaced Times Tables Rock Stars, XtraMath and the Mathplus apps with three games whose concept and gameplay are close to DiviRush, each checked on its official page: [[Topmarks Online Ltd (n.d.) - Hit the Button]], [[Gamini (2026) - Division Crazy Maths Game]] and [[AICO Apps (2026) - Division Math Fun]].
  - New file: `Manuscript/LAMBERTO -CHAPTER 2- REVIEW OF RELATED LITERATURE (new related projects).docx`. 32 sources (25 from 2021–2026, 7 older); De Las Peñas et al. (2023) left with the Mathplus apps. Body on pages 1–13, BIBLIOGRAPHY from page 14.
  - Figures 1–3 are now the first official screenshot of each Google Play listing, downloaded with the researcher's approval and saved in `attachments/` (`topmarks-hit-the-button-img01.png`, `gamini-division-crazy-maths-game-img01.jpg`, `aico-apps-division-math-fun-img01.png`). The captions say what each shows: a Times Tables round, a title screen, and a division question with three answer choices. Body on pages 1–14, BIBLIOGRAPHY from page 15.
  - Open: the Hit the Button and Crazy Maths screenshots are not division game screens; the vault's Chapter II note still has the old projects.

## 2026-12-01 — Chapter II v6 in the sample chapter's layout

- Read the vault and the latest draft, [[Chapter II Draft 2026-11-30]] (v5).
- Wrote [[Chapter II Draft 2026-12-01]] (v6) in plain language, in the section layout of the sample chapter and LandGrand v4. The change is recorded as [[D-034 Chapter II Layout Like the Sample Chapter]].
  - Changed from v5: there are no theme subheadings, Related Projects is its own section with three official screenshots (Figures 1–3), Table 1 is dropped, and effect-size numbers are replaced with plain words.
  - Kept from v5: the same 33 sources and facts.
- Built `Manuscript/Chapter II Draft 2026-12-01.docx` with Word, since `tools/build-docx.js` cannot place images. The format is D-005, with double spacing. The body runs from page 1 to page 13, and the BIBLIOGRAPHY from page 14 to page 19.
- The screenshots are saved as `attachments/chapter-ii-draft-2026-12-01-img01–03`. They come from ttrockstars.com, home.xtramath.org (its sign-in screen only) and the Mathplus apps page. None of these sites states a reuse license.
- Open: the researcher reviews v6. Nothing is committed.
- Later the same day: brought the related notes in line with v6. The [[Chapter II RRL Checklist]] links to v6, [[Chapter II Writing Rules]] has a 2026-12-01 amendment for D-034, [[D-033 Chapter II Announcement and Writing Rules]] notes that D-034 replaces its point 4, [[Chapter II Source Matrix]] lists v6 under `cited_in`, and [[Open Questions]] has a 2026-12-01 section.
- Checked that Chapter I and Chapter II connect through the four specific objectives, and fixed four gaps:
  - [[Chapter 1 - Introduction (Revised Draft 2026-12-01)]]: objective 4 and step 6 now say that the correct answer shows after an incorrect answer too, as the built game does. Word file: `Manuscript/Chapter 1 - Introduction (Revised 2026-12-01).docx`.
  - [[Game Spec]]: core loop step 5 now records the wrong-tap reveal.
  - [[Chapter II Draft 2026-12-01 v2]] (v7): each theme names its objective, the adaptive design is linked to the second theme and the Synthesis, and the third theme covers the saved records, visuals and sounds. Word file: a copy of the v6 Word file with the same changes; body on pages 1–14, BIBLIOGRAPHY from page 15.
  - Earlier versions stay unchanged. Nothing is committed.
- Filled the missing Chapter I information with the researcher's answers in [[Chapter 1 - Introduction (Revised Draft 2026-12-01 v2)]] (Word file `Manuscript/Chapter 1 - Introduction (Revised 2026-12-01 v2).docx`):
  - Survey on August 11, 2026, continued in September 2026; parents of Grade 4–6 learners at a PTA meeting and teachers, all of whom agreed to answer.
  - The researcher's September 2026 observation and the Grade 4 Mathematics teacher's statement are the local evidence for Problem 1. [[D-006 Survey Evidence for Division]] is settled.
  - Problem 4 now claims only that printed worksheets cannot mark answers as they are written, because no evidence on feedback timing exists yet.
  - Scope: Android 10 or later.
  - Open: evidence for Problem 4; "picked at random" left out of the selection method (confirmed by the researcher); [[Chapter II Draft 2026-12-01 v2]] still says Android 10 to 14 in its Synthesis.

## 2026-11-30 (Chapter II submission requirements and draft v5)

### Done

- Saved the class announcement on Chapter II word for word as [[Chapter II RRL Submission Requirements]].
- Added a working checklist with a 20-row source tracker, theme headings and synthesis prompts as [[Chapter II RRL Checklist]].
- Wrote [[Chapter II Draft 2026-11-30]] (v5) from v4 by the announcement and [[Chapter II Writing Rules]]:
  - **Themes:** four, one per specific objective, each with a comparison paragraph on similarities, differences and gaps.
  - **Synthesis:** a closing section before the bibliography.
  - **Sources:** 33 in all, 23 of them from 2021–2026. Nine older studies were replaced with opened 2021–2026 studies (rows 40–48 of [[Chapter II Source Matrix]]), and Wells (n.d.) was dropped.
- Exported v5 to Word: the body fills pages 1–15, and the bibliography starts on page 15.

### Decided

- [[D-033 Chapter II Announcement and Writing Rules]]: the announcement wins where it differs, on source years, themes and the synthesis heading. At least 30 sources and the BIBLIOGRAPHY heading stay. Recorded as the 2026-11-30 amendment in [[Chapter II Writing Rules]].

### Open

- Confirm the new headings and the seven older sources with the adviser ([[Open Questions]], Chapter II – 2026-11-30).
- Six new sources were read at abstract level only.
- The due date was not in the announcement, so it is TBD.

## 2026-11-24 (Trophy pages, Records tiles and picture lessons)

### Done

- Built [[D-032 Trophy Pages, Records Tiles and Picture Lessons]]:
  - **Trophies:** 12 to a page, 3 pages, with ◀ 1/3 ▶ under the grid. The arrow turns grey at the ends, and a swipe also turns the page.
  - **Records:** six colour tiles with an icon, a big number and a name, and "Stars in each Episode" with a badge in each Episode's world colour. A tick and a flame icon were added.
  - **How to Play:** seven picture lessons taught by the learner's Buddy at a bit over half size, talking in a big speech bubble. The pictures use the real game parts. "Try it!" asks 12 ÷ 3 with no timer and gives the times-table hint after a wrong tap. Nothing is saved, and the points rules are left out.
  - **First time:** the lessons open once after the Welcome screen.
- A bug was found and fixed: a right answer bounced its bubble back to full size. In the lessons the bubbles are smaller, so it now springs back to its own size.
- 212 automatic tests pass, and the APK was rebuilt. All screenshots were taken again, with new ones: 36 (Stars lesson), 37 (Try it!) and 38 (Trophies page 2).

### Decided

- [[D-032 Trophy Pages, Records Tiles and Picture Lessons]]: Trophy pages of 12 with arrows, colour tiles for the Records, and How to Play as picture lessons taught by the Buddy, ending with a practice item.

### Open

- Phone tryout: check that the swipe works with a finger, and that Grade 4 learners follow the lessons. The Buddy's lines can be tuned after watching them.

## 2026-11-24 (more Trophies, Trophy art and Featured Trophy)

### Done

- The researcher asked for more achievements, art for each one, a perfect or streak achievement, and a way to show one. Built [[D-031 More Trophies, Trophy Art and Featured Trophy]]:
  - **New Trophies:** 14, for 26 in all, after the first 12. Among them are Super Streak (30 right in a row across Levels) and Perfect Run (10 of 10 in all 5 Levels of a Difficulty).
  - **Pictures:** each Trophy has its own drawn picture in a ring coloured by group: gold for progress, blue for accuracy, green for practice. One not yet earned shows its picture in grey with a small lock. The Level end banner shows the new Trophy's picture.
  - **New saved facts** (save layout version 4):
    - Levels played but not passed yet, and comebacks, for Try Again;
    - days played, for Three Days;
    - the streak carried across Levels, for Super Streak.
  - **Featured Trophy:** the learner picks one earned Trophy, or None, on the Profile. It shows there and small on the Main menu's Profile pill.
- 203 automatic tests pass, and the APK was rebuilt. All screenshots were taken again with the screen on. 02, 12, 30, 34 and 35 show the new pictures and the Featured Trophy.

### Decided

- [[D-031 More Trophies, Trophy Art and Featured Trophy]]: 26 Trophies with a picture each, a grey picture and a lock until earned, and a Featured Trophy.

### Open

- Phone tryout: check that the Trophy pictures and the grey look are clear on a small phone, and try the Featured Trophy picker.
- "Perfect score" was settled as all answers right, not the most points, because points depend on speed (D-023).

## 2026-11-24 (Profile, Nickname and new bottom bar)

### Done

- Built [[D-030 Profile, Nickname and New Bottom Bar]]:
  - **Welcome screen:** a first-time player sees it once after "Tap to Start". Ana and Migo say hello, the learner types a Nickname (with the tip "Use a nickname, not your full name.") and picks a Buddy, and Next opens the Main menu.
  - **Main menu:** a Profile pill at the top left with the Buddy's face and the Nickname. The bottom bar is How to Play, Trophies, Settings and Exit. The count pills, My Records and the top Exit button are gone. Only the chosen Buddy's mascot shows; with Both, Ana and Migo take turns.
  - **Profile:** the big face, the Nickname with a pencil to change it, the Buddy picker, and the counts of Stars, Trophies and Levels passed.
  - **Trophies:** Trophies and Records tabs. Tapping a Trophy shows its goal and the day it was earned, or how far along the learner is.
  - **Save file:** version 3 keeps the Nickname, the Buddy and each Trophy's date. Older saves still load, and their Trophies say "Earned before dates were kept".
- A bug was found and fixed: the mascot pictures were looked up as "mascot_Ana" while the files are "mascot_ana". Windows does not mind, but an Android build would not find them.
- The screenshot tool now waits for the computer's own save to load before it sets the example data, so that data no longer mixes in.
- 185 automatic tests pass, and the APK was rebuilt.
- Screenshots:
  - New: 33 (Welcome), 34 (Profile), 35 (Trophy card) and 31 (Records tab, in place of My Records).
  - Taken again with the screen on: all the others, including 29 (Exit card) and 32 (Migo waving), which were still open from D-029.

### Decided

- [[D-030 Profile, Nickname and New Bottom Bar]]: a Nickname and a Buddy kept only on the phone; a Profile at the top left; Trophies with a Records tab and dated Trophy cards; How to Play, Trophies, Settings and Exit in the bottom bar.

### Open

- Phone tryout: check that the keyboard does not cover the Nickname box on the Welcome screen and the Nickname card, and check the new screens on a small phone.
- Whether the mascots should greet the learner by Nickname ("Hi, Bea!") is not decided.
- "Start over" (reset) still needs its own grill.

## 2026-11-24 (refined mascot arms and overhead wave)

### Done

- The researcher asked for the mascot art to be fixed further. Built in game commit `d4f721d`: the arms are one smooth outline from sleeve to a five-finger hand and taper towards the wrist; the uniforms were redrawn; on a tap the right arm lifts above the head, the elbow bends and the forearm waves three times, then the arm lowers to its idle swing. The bent arm uses a shared 19-picture sheet. Checked afterwards: every new code line has a comment, and all 159 automatic tests pass. The APK was rebuilt.

### Decided

- [[D-029 Refined Mascot Arms And Overhead Wave]]: shaped arms, clearer hands, redrawn uniforms, and an overhead wave from the elbow.

### Open

- Only screenshot 02 (Ana) was taken again, because the screen was locked. 29 (Exit card) and 32 (Migo waving) still show the D-028 drawing and need retaking with the screen on.
- The overhead wave should be watched on a phone during the phone tryout.

## 2026-11-24 (balanced mascots with five fingers)

### Done

- The researcher asked for five fingers and for the head, body and legs to be balanced for both characters. Built: the head is drawn 18% smaller, the top and the skirt or shorts sit higher, and the legs are longer, so Ana and Migo are about 3.5 heads tall at the same 780-pixel height. Each hand now has five fingers held loosely together; while waving, the right hand opens wide with all five fingers spread, then closes again. Both share the same build. 159 automatic tests pass; the APK was rebuilt.

### Decided

- [[D-028 Balanced Mascots With Five Fingers]]: about 3.5 heads tall, five-finger hands that open wide when waving, the same build for both.

### Open

- The first screenshot run caught only 02 (Ana) because the screen locked; with the screen on, 29 (Exit card) and 32 (Migo waving with his hand open) were taken again with the balanced mascot.

## 2026-11-23 (bigger mascots with more moves)

### Done

- The researcher asked for more animation for the mascot and for its art to be fixed, because it was too small. Built the same day: Ana and Migo are now about 780 pixels tall, drawn at that size so they stay sharp, with chunkier arms, legs and top, a pink backpack behind the shoulders, shiny shoes and a shine on the hair. The head is drawn in layers, so the mascot blinks every 2 to 5 seconds, and while talking the head nods and tilts and the eyebrows lift. The arms swing gently when idle; the waving arm stops swinging while it waves. The mascot drops in with a bounce when the Main menu opens. The speech bubble now floats over the sky above the head. 159 automatic tests pass; the APK was rebuilt.
- Screenshots 02 (Ana, quiet), 29 (Exit card) and 32 (Migo, tapped, waving and talking) were taken again; the first run caught the Start-up menu for 02, so 02 was taken in a second run.

### Decided

- [[D-027 Bigger Mascots With More Moves]]: about 1.5 times bigger with the bubble floating above the head; chunkier body, backpack, hair shine and lifting eyebrows; blinking, nodding while talking and swinging arms; a bounce when the Main menu opens.

### Open

- The backpack shows only a little between the top and the arms; make it bigger if the researcher wants it to show more.
- Check the new moves on a phone during the tryout.

## 2026-11-23 (full-body moving mascots)

### Done

- The researcher asked for the mascot to be shown full body and moving. Built the same day: Ana and Migo are now drawn from head to toe in five parts (body and legs, two arms, head smiling, head talking), 520 pixels tall. When idle they breathe and sway from the feet; a tap makes one arm wave hello while the line is typed. The old float is removed. 155 automatic tests pass; the APK was rebuilt.

### Decided

- [[D-026 Full-Body Moving Mascots]]: school uniform (Ana a navy skirt, Migo navy shorts, white socks, black shoes); breathe and sway when idle; wave hello on a tap; about 520 pixels tall with the bubble above.

### Open

- The first screenshot run failed part way because the screen locked; with the screen on, screenshots 02 (Ana, quiet), 29 (Exit card) and 32 (Migo, tapped, waving and talking) were taken again with the full-body mascot.
- Check the sway and wave on a phone during the tryout.

## 2026-11-23 (Main menu play-first layout raised)

### Done

- The researcher asked for a cleaner Main menu and for drafts. Three arrangements were drawn as phone mockups: A (one hero card), B (play first with a bottom bar) and C (center stage).

### Decided

- [[D-025 Main Menu Play-First Layout]]: B. Count pills and an Exit door along the top, the mascot in the middle with its bubble above, one huge Play, and How to Play, Trophies, My Records and Settings in one bottom bar. At the researcher's request, the mascot's bubble shows only when the mascot is tapped, then fades away.

### Open

- Built D-025 the same day: count pills and a small pink Exit at the top, the mascot floating in the middle with its bubble hidden until tapped, one huge Play, and a white bottom bar with How to Play, Trophies, My Records and Settings. 152 automatic tests pass; the APK was rebuilt.
- The first screenshot runs failed because the computer screen was locked or asleep; with the screen on, screenshots 02 (Ana, quiet), 29 (Exit card) and 32 (Migo, tapped and talking) were taken again with the new layout.

## 2026-11-23 (talking mascots raised)

### Done

- Pushed both repos at the researcher's OK. The researcher asked for a neater Main menu and a talking student mascot.

### Decided

- [[D-024 Talking Student Mascots]]: Ana and Migo, Filipino Grade 4 learners in school uniform, take turns at the top of the Main menu; their words are typed into a speech bubble with a moving mouth (no voice): a greeting, hints from the learner's progress, and division tips. The Main menu is spaced evenly with no big gap.

### Built later the same day

- D-024: Ana and Migo were drawn with the art tool (two frames each: smiling and talking) and take turns at the top of the Main menu, typing their lines into a speech bubble while their mouths move; tapping shows the next line. The Main menu is now one centred block with even gaps, and the old logo and its sparkle are gone.
- At the researcher's request, Migo's talking mouth was redrawn plain dark, with no red or pink, because the first drawing looked like lipstick.
- Tests: 5 new automatic tests (152 in all, all passing headless). Screenshots 02 and 29 taken again, and 32 (Migo) added. The APK was rebuilt.

### Open

- The names Ana and Migo were taken from the option's example; the researcher may change them.

## 2026-11-23 (Main menu dashboard, Trophies and My Records raised)

### Done

- Pushed both repos at the researcher's OK.
- The researcher asked for a better Main menu look and background (it matched the Start-up menu), achievements and learner stats built into it, a clean look, and no title on the Main menu. Checked the vault: "achievement" in the manuscript means learning achievement, and Chapter 1 says game records are not a measure of it, so the rewards are called Trophies. Searched the web for design guidance on children's menus and on badges in learning.

### Decided

- [[D-022 Main Menu Home Dashboard]]: a home dashboard on its own candy sky, with no title.
- [[D-023 Trophies and My Records]]: twelve Trophies for progress, accuracy and practice (none for speed), a banner on Level end, and a My Records screen of game records; new terms Trophy and My Records added to [[CONTEXT]].

### Built later the same day

- D-022: the Main menu is now a home dashboard on its own candy sky (pink to lavender, floating numbers 1–10 and ÷ signs), with no title: a small floating logo, a "My progress" card, a big breathing Play button, four icon tiles (How to Play, Trophies, My Records, Settings) and a small Exit. Two new icons were drawn (a Trophy and a bar chart).
- D-023: the twelve Trophies, a "Trophy earned!" banner on Level end, a Trophies screen and a My Records screen. Each play now saves Levels played, correct answers, best streak and time played in `user://save.cfg` (save layout version 2; older saves still load). Trophies already earned by saved bests are given quietly when the game starts.
- Tests: 12 new automatic tests (147 in all, all passing headless). New screenshots 30 (Trophies) and 31 (My Records); 02, 12 and 29 taken again. The APK was rebuilt.

### Open

- *Assumed*: "remove the Title" keeps the small ÷ logo on the Main menu; the researcher may ask to remove it too.
- Try the Trophies and My Records on a phone.

## 2026-11-23 (game code: music, backgrounds and Exit revisions)

### Done

- Pushed both repos (game and vault) at the researcher's OK, so the next work starts a fresh update.
- The researcher asked for different music and design on the Main menu, the level selection and the gameplay, so the game does not repeat, and for a confirmation before Exit. Checked more CC0 music on OpenGameArt.org and downloaded, with the researcher's OK, "Happy Clappy Loop", "Happy Vibes", "Cozy Puzzle In-Game 2" and "Children's Game Music 4 – Activity".

### Decided

- [[D-020 Music and Backgrounds by Area and Episode]]: one track for the Main menu area, one for the selection screens, and one for each Episode during play; the Main menu area keeps its sky, the selection screens get their own, and each Episode gets its own world (day, meadow, sunset, night).
- [[D-021 Exit Confirmation]]: a "Leave DiviRush?" card with Stay and Exit, also for Android Back on the Start-up menu.

- Built D-020: six music loops (made by `tools/convert_audio.sh`, all at the same loudness) and a new `SkyBackground` with six looks, replacing the one bubble sky. Built D-021: a "Leave DiviRush?" card on Exit and on Android Back from the Start-up menu; the "Paused" card now shares its look.
- Tests: 13 new automatic tests (135 in all, all passing headless). The APK was rebuilt (64.8 MB).

### Open

- Listen to the new music and look at the new skies on a phone.

### Later the same day

- The first screenshot runs failed because the computer screen was locked or asleep (the tool saved the same frame many times); those pictures were put back. With the screen on, screenshots 05–28 were taken again with the new skies, and `29_exit_confirm` shows the "Leave DiviRush?" card.

## 2026-11-23 (game code: sound effects revision)

### Done

- The researcher found the click sound robotic in the menus and in a Level. All six sound effects came from the same square-wave code, so all six were replaced.
- Downloaded, with the researcher's OK, Kenney's "Interface Sounds" (CC0, 834.5 KB) and picked one sound for each: tap `select_002`, correct `confirmation_001`, wrong `error_006`, time-up `minimize_006`, Star `glass_001`, pop `drop_002`. The file names in the game stayed the same, so no game code changed.
- `tools/convert_music.sh` became `tools/convert_audio.sh` and now also makes the sound effects (loudness set, peaks limited). `tools/build_audio.gd` was removed: nothing in the game is composed in code any more.
- Tests: 3 new automatic tests (122 in all, all passing headless). The APK was rebuilt.
- Every candidate sound is in the game folder's `build/listen/sfx/` for listening (not part of the game; `build/` is ignored by Git and, through a `.gdignore` file, by Godot).

### Decided

- [[D-019 Sound Effects]]: all six sound effects from Kenney's Interface Sounds; [[D-009 Art Style and Music]] and [[D-018 Background Music]] note the change.

### Open

- Listen to the six sounds in the game and swap any that do not fit (one line each in the tool).
- Credit Kenney's Interface Sounds in the manuscript, with the music credits.

## 2026-11-23 (game code: background music revision)

### Done

- The researcher found the code-made music robotic and asked for better music from the web. Checked free CC0 music on OpenGameArt.org and kenney.nl and confirmed each licence on its page.
- Downloaded, with the researcher's OK, heartade's "Children's Game Music 3 – Home" and "1 – Picnic" and Kenney's "Music Jingles" (CC0). New tool `tools/convert_music.sh` turns them into the game's three OGG files (2.2 MB in all), with smooth loop joins.
- The game now plays "Home" on the menus, "Picnic" during play and a saxophone jingle on a passed Level. The music part of `tools/build_audio.gd` and the old WAV music were removed; the sound effects are unchanged (only the pop's tiny noise burst was made again).
- Tests: 3 new automatic tests (119 in all, all passing headless). The APK was rebuilt.

### Decided

- [[D-018 Background Music]]: menu "Home" and play "Picnic" by heartade, win jingle Kenney saxophone tune 02; [[D-009 Art Style and Music]] notes the change.

### Open

- Listen to the new music on a phone, especially the loop joins and the win jingle (another Kenney tune can be picked in one line of the tool).
- Credit heartade and Kenney in the manuscript (CC0 does not require it, but it is good practice).

## 2026-11-23 (game code: Main menu revision)

### Done

- Checked the Main menu against the other screens at the researcher's request ("make it more exciting and visually align"). Found: the four buttons rock on separate timers and look crooked; the logo is smaller than on the Start-up menu and the tagline is missing; a wide empty band is left at the bottom; the buttons have no icons while the Settings rows do.
- Built [[D-017 Main Menu Look]]: four new icons were drawn with the art tool (play arrow, question mark, gear, door); the Main menu now has a floating logo with a sparkle every 3 s, a title whose letters bounce in and wave, the tagline, a total-Stars pill, and four straight buttons with icons where only Play breathes.
- Tests: 8 new automatic tests (116 in all, all passing headless). Screenshot 02 was taken again; the other screenshots are unchanged. The APK was rebuilt.

### Decided

- [[D-017 Main Menu Look]]: straight, lined-up buttons with drawn icons, only Play breathing; a big floating logo with a sparkle, a waving title and the tagline; a total-Stars pill (earned / 180).

### Open

- See the new Main menu move on a real phone; still open from before: the pause check on a phone, the release keystore and timer tuning.

## 2026-11-23 (game code: Paused card choices)

### Done

- Amended [[D-015 Pause When the App Leaves the Screen]] at the researcher's request: the "Paused" card now has Resume, Restart and Levels buttons, styled like the Level end buttons. Restart plays the Level again from item 1; Restart and Levels save nothing from the stopped play.
- Tests: 2 new automatic tests (108 in all, all passing headless). The APK was rebuilt. New screenshot 28 shows the card with its three buttons.

### Decided

- The three choices on the "Paused" card (D-015 amendment).

### Open

- Screenshot 28 (Paused card) was first taken while the computer screen was locked, which the screenshot tool cannot draw; it was taken again with the screen on and now shows all three buttons.
- Check the pause on a real phone; still open from before: the release keystore and timer tuning.

## 2026-11-22 (game code: pause and renderer revisions)

### Done

- Built [[D-015 Pause When the App Leaves the Screen]]: when the app leaves the screen during a Level, the timer and the wait between items stop, and a "Paused" card hides the item and bubbles. "Go on" brings them back with the seconds that were left. There is no Pause button.
- Built [[D-016 Renderer for Low-Cost Phones]]: the game now uses Godot's Compatibility renderer (OpenGL ES 3). All screenshots were taken again and look the same; the rebuilt APK asks for OpenGL ES 3.0 and no longer needs Vulkan.
- Tests: 6 new automatic tests for pausing (106 in all, all passing headless). New screenshot in the game repo: 28 Play screen with the "Paused" card.

### Decided

- [[D-015 Pause When the App Leaves the Screen]] and [[D-016 Renderer for Low-Cost Phones]], settled earlier today.

### Open

- Check both revisions on a real phone: leave the app mid-item (Home button, a call) and come back; and check the game starts and runs smoothly on the oldest phone available.
- More game revisions from the researcher may follow.
- Still open from before: the release keystore; tune the timers in the tryout.

## 2026-11-22 (game revisions raised)

### Done

- Reviewed the finished game code for risks on real phones. Two revisions were added to the revision list as open decisions; no code changed.

### Decided

- Nothing yet.

### Open

- [[D-015 Pause When the App Leaves the Screen]]: the item timer keeps running when the learner leaves the app.
- [[D-016 Renderer for Low-Cost Phones]]: the Mobile renderer needs Vulkan, which many low-cost Android 10 phones handle poorly.
- More game revisions from the researcher are still to come; they will be settled together.

## 2026-11-22 (game code: first Android APK)

### Done

- Built the first Android APK of the game: `build/DiviRush.apk` in the game repo (58.6 MB, not kept in Git). Package `com.divirush.game`, version 0.1.0, minimum Android 7.0 (covers Android 10–14), target API 36, for arm64 and armv7 phones. It is debug-signed and checked with apksigner. Tests, tools and the test add-on are not inside.
- Set up the build as in [[D-014 Android Build Setup]]: the official Godot 4.7.2 Android export templates (checked by SHA-512), the JDK 17 and Android SDK that came with Unity, and Godot's debug keystore.
- To build again: in the game repo, run Godot with `--headless --path . --export-debug "Android" build/DiviRush.apk`.

### Decided

- [[D-014 Android Build Setup]]: official templates, Unity's JDK and SDK, a debug key for the tryout, and the package name `com.divirush.game`.

### Open

- Install the APK on an Android phone and play it by hand; no phone was connected during this session.
- Make the release keystore (the researcher keeps its password) before the final build.
- Tune the 15 s, 10 s and 7 s timers in the tryout.

## 2026-11-22 (game code: polish)

### Done

- The ☐ of missing-number items is now drawn as a thick rounded box in the text colour, on the item card and the Level cards, instead of the thin stand-in font sign.
- Answer bubbles pick their font size by digits (1, 2 or 3), so 100 fits inside the bubble; checked on screen.
- The best Stars on the Level cards now sit on a small white pill, so gold Stars stand out on the yellow cards.
- An automatic run-through plays every Level of every Episode on Easy, Medium and Hard with the real item banks: every item shows the right number of different bubbles with the answer among them, a perfect play passes, and passing in order opens every Level.
- Tests: 7 new automatic tests (100 in all, all passing headless). All screenshots in the game repo `docs/screenshots/` were taken again to show the new look.

### Decided

- Nothing new.

### Open

- Hand play on a real device is still to do; the run-through checks the rules and items, not how the game feels.
- Still open from before: tune the 15 s, 10 s and 7 s timers in the tryout; build the Android APK and test on a phone.

## 2026-11-22 (game code: Episode 4)

### Done

- Episode 4 (Fact Families) → Easy, Medium and Hard → Levels 1–5 can now be played in the game repo. It opens after Episode 3 Easy Level 5 is passed and no longer shows "Coming soon". All four Episodes are now built.
- Its Levels follow [[D-013 Episode 4 Levels and Missing-Number Items]]: each Level has one fact from every table ÷1–÷10, 50 different facts in all. Level 1 hides the quotient, Level 2 the divisor, Level 3 the dividend, Level 4 mixes 5 divisor and 5 dividend items, Level 5 mixes 2 quotient, 4 divisor and 4 dividend items. The cards show "÷ ?", "÷ ☐", "☐ ÷", "Mix ☐" and "Mix".
- New wrong-answer rules in `WrongAnswers` for a hidden dividend: far multiples (Easy), nearest multiples (Medium) and neighbouring facts (Hard), all inside 1–100. Hidden-divisor items use the [[D-011 Medium and Hard Wrong Answers]] rules with the quotient as the fact-family partner. The Episode 1–3 item banks did not change.
- Tests: 16 new automatic tests for the missing-number rules and the Episode 4 item bank (93 in all, all passing headless). A code review found two small style points (whole-number division warnings, one untyped variable), both fixed.
- New screenshots in the game repo `docs/screenshots/`: 24 Episode select with Episode 4 open, 25 Episode 4 Level select, 26 Easy Play with a missing divisor (25 ÷ ☐ = 5), 27 Hard Play with a missing dividend (☐ ÷ 8 = 8 with 80, 64, 72 and 56).

### Decided

- Nothing new; the build follows D-013.

### Open

- The ☐ is drawn by Godot's fallback font, a little thinner than Fredoka's digits; it may need a thicker drawn box.
- A 3-digit bubble (100, from ☐ ÷ 10 = 10) has not been seen on screen yet; 2-digit bubbles fit well.
- Not every Episode 4 Level has been played by hand yet.
- Still open from before: the gold Stars are hard to see on the yellow Level cards; tune the 15 s, 10 s and 7 s timers in the tryout; test on an Android phone.

## 2026-11-22 (design: Episode 4 decisions)

### Done

- Settled the Episode 4 (Fact Families) design before building it. No game code changed.
- Updated [[Game Spec]] (Difficulty, Items, Open items) and pointed the "Still open" line of [[D-011 Medium and Hard Wrong Answers]] to the new decision.

### Decided

- [[D-013 Episode 4 Levels and Missing-Number Items]]: one hidden kind per Level (L1 missing quotient, L2 missing divisor, L3 missing dividend, L4 divisor and dividend 5 / 5, L5 quotient, divisor and dividend 2 / 4 / 4); one fact from each table ÷1–÷10 per Level, with no fact repeated across the five Levels.
- A hidden divisor uses the D-011 wrong-answer rules, with the quotient as the fact-family partner. A hidden dividend uses multiples of the divisor inside 1–100: far multiples for Easy, nearest multiples for Medium, neighbouring facts for Hard, and the nearest unused multiples when too few.
- Working values: the Level card labels "÷ ?", "÷ ☐", "☐ ÷", "Mix ☐" and "Mix"; random picks with a fixed seed.

### Open

- Build Episode 4 in the game repo: the hidden-dividend rules in `WrongAnswers`, the Episode 4 item bank, tests and screenshots.
- Check that the Fredoka font shows ☐ on the item card and the Level cards, and that 2- and 3-digit answers (up to 100) fit in the bubbles.
- Still open from before: the gold Stars are hard to see on the yellow Level cards; tune the 15 s, 10 s and 7 s timers in the tryout; test on an Android phone; not every Level has been played by hand.

## 2026-11-22 (game code: Episode 3)

### Done

- Episode 3 (Hard Facts: ÷6, ÷7, ÷8, ÷9) → Easy, Medium and Hard → Levels 1–5 can now be played in the game repo. It opens after Episode 2 Easy Level 5 is passed, as set in [[D-008 Episodes, Difficulty and Scoring]], and no longer shows "Coming soon".
- Its Levels follow [[D-012 Episode 3 Levels]]: Level 1 = ÷6, Level 2 = ÷7, Level 3 = ÷8, Level 4 = ÷9, each with answers 1–10; Level 5 = mixed review of 2 ÷6, 3 ÷7, 3 ÷8 and 2 ÷9 facts. Every item has its Easy, Medium and Hard wrong answers by the [[D-010 Game Code Foundations]] and [[D-011 Medium and Hard Wrong Answers]] rules. The largest dividend is 90.
- The Level cards show "÷6" to "÷9" and "Mix" with no labels of their own. The Episode 1 and 2 item banks did not change.
- Tests: 6 new automatic tests for the Episode 3 item bank (77 in all, all passing headless).
- New screenshots in the game repo `docs/screenshots/`: 21 Episode select with Episode 3 open, 22 Episode 3 Level select, 23 Episode 3 Play on Hard (72 ÷ 8 with 9, 8, 10 and 7).

### Decided

- [[D-012 Episode 3 Levels]]: Levels 1–4 use ÷6, ÷7, ÷8, ÷9 in counting order; Level 5 mixes 2 ÷6, 3 ÷7, 3 ÷8 and 2 ÷9 facts, giving more practice to ÷7 and ÷8; the Level cards need no labels of their own.

### Open

- Episode 4 (Fact Families) is next: its Level plan, which number is hidden (divisor or dividend), the wrong-answer range for hidden dividends up to 100, and how the ☐ shows on the item card.
- Not every Episode 3 Level has been played by hand yet; it was checked through automatic tests of every item and screenshots.
- Still open from before: the gold Stars are hard to see on the yellow Level cards (seen again in screenshot 22); tune the 15 s, 10 s and 7 s timers in the tryout; test on an Android phone.

## 2026-11-22 (game code: Episode 2)

### Done

- Episode 2 (Middle Facts: ÷3, ÷4) → Easy, Medium and Hard → Levels 1–5 can now be played in the game repo. It opens after Episode 1 Easy Level 5 is passed, as set in [[D-008 Episodes, Difficulty and Scoring]], and no longer shows "Coming soon".
- Its Levels follow [[D-011 Medium and Hard Wrong Answers]]: Level 1 = ÷3, Level 2 = ÷4, Level 3 = both with answers 1–5, Level 4 = both with answers 6–10, Level 5 = mixed review of 5 ÷3 and 5 ÷4 facts. Every item has its Easy, Medium and Hard wrong answers by the [[D-010 Game Code Foundations]] and D-011 rules.
- Level cards can now carry their own label. Episode 2 Levels 3 and 4 show "Mix 1–5" and "Mix 6–10", so they are not confused with the Level 5 "Mix". Episode 1 is unchanged.
- Tests: 6 new automatic tests for the Episode 2 item bank (71 in all, all passing headless).
- New screenshots in the game repo `docs/screenshots/`: 18 Episode select with Episode 2 open, 19 Episode 2 Level select, 20 Episode 2 Play (Level 3).

### Decided

- Working value: the card labels "Mix 1–5" and "Mix 6–10" for Episode 2 Levels 3 and 4. They can be reworded without a new decision.

### Open

- Episode 4 Level plan, and the wrong-answer range for items that hide the dividend.
- Not every Episode 2 Level has been played by hand yet.

## 2026-11-22 (game code: Medium and Hard for Episode 1)

### Done

- Episode 1 (Easy Facts) → Medium → Levels 1–5 and → Hard → Levels 1–5 can now be played in the game repo (`D:\LAMBERTO\divi-rush`). They follow the unlock rules in [[D-008 Episodes, Difficulty and Scoring]]: passing Easy Level 5 opens Medium, passing Medium Level 5 opens Hard. Medium and Hard no longer show "Coming soon".
- Medium shows 4 bubbles and a 10 s timer; Hard shows 4 bubbles and a 7 s timer. The same 5 Levels and facts as Easy are used; only the bubbles, wrong answers and timer change.
- Every Episode 1 item now stores 3 Medium and 3 Hard wrong answers, made by the rules in [[D-011 Medium and Hard Wrong Answers]]. The Easy wrong answers and the Level 5 mix did not change.
- Play screen: the 4 bubbles of Medium and Hard overlapped; they now sit in an even 2 × 2 square with a gap between them.
- Tests: 21 new automatic tests (65 in all, all passing headless) for the Medium and Hard wrong-answer rules, the Episode 1 item bank, Medium and Hard play (4 choices, 10 s and 7 s, time-out counts as wrong), unlocking, and saving each Difficulty's bests on its own.
- New screenshots for Chapter III in the game repo `docs/screenshots/`: 13 Difficulty select with Medium open, 14 Medium Level select, 15 Medium Play, 16 Hard Level select, 17 Hard Play.

### Decided

- [[D-011 Medium and Hard Wrong Answers]]: Medium wrong answers are the closest numbers first (1 away, then 2, then 3) inside 1–20. Hard wrong answers are the fact family answer (the divisor) and then answer −1 and +1. When too few exist, the nearest unused numbers fill the gap. Episode 2's Levels are ÷3; ÷4; both with answers 1–5; both with answers 6–10; and a mixed review of 5 ÷3 and 5 ÷4 facts.

### Open

- Episode 4 (Fact Families) Level plan, and the wrong-answer range for its missing-number items that hide the dividend (up to 100).
- On the Level select screen the earned gold Stars are hard to see on the yellow Level cards (seen in the Easy, Medium and Hard screenshots). A design check is needed.
- The Medium and Hard screens were checked through screenshots and automatic tests of every item; not every one of the 10 new Levels has been played by hand yet.
- Still open from before: tune the 15 s, 10 s and 7 s timers in the tryout; test on an Android phone; the package name and app version are working values.

## 2026-11-22 (game code: first playable slice)

### Done

- Built the first playable slice of the game in the game repo (`D:\LAMBERTO\divi-rush`, Godot 4.7.2): Start-up menu → Main menu → Episode select → Difficulty select → Level select → Play → Level end. Episode 1 (Easy Facts) → Easy → Levels 1–5 can be played; Episodes 2–4, Medium and Hard show with a lock and follow the unlock rules in [[D-008 Episodes, Difficulty and Scoring]].
- Main menu: Play, How to Play (short rules screen), Settings (Music, Sound effects and Vibration on/off, saved), Exit.
- Play screen as in the approved style sample: top bar, 10 progress dots, timer bar (green → yellow → red), streak badge, item card and 3 answer bubbles on Easy. Bubbles pop green with a sparkle when correct and turn red and shake when wrong; a time-out shows the correct answer.
- Level end: Stars fill one by one, with a "New best!" tag; each Level's best Stars, score and time are saved on the device.
- Game rules (points, streak bonus, Stars, Pass, unlocking, time-out, saving) are plain GDScript classes with 44 automatic tests (GUT); all pass headless.
- Art: flat cartoon SVG drawings with matching PNG sprite sheets on a fixed grid (frame size in the file name), editable in Piskel or Clip Studio Paint EX. Font: Fredoka (OFL).
- Music: three original chiptune tracks (menu loop, play loop, win jingle) and six sound effects, composed in code, on separate Music and SFX audio buses.
- Android export preset (portrait, vibration permission) added.
- Screenshots of every screen for Chapter III: game repo `docs/screenshots/` (01 Start-up menu to 12 Level end).

### Decided

- [[D-010 Game Code Foundations]]: item banks as Godot Resource (`.tres`) files; save file `user://save.cfg` (ConfigFile); GUT for tests; Fredoka font; Levels 1–4 use one divisor each and Level 5 is mixed; the streak bonus starts on the 4th correct answer in a row; best time comes only from passed plays. This settled the last OPEN item in [[Game Spec]].

### Open

- Medium and Hard wrong answers: [[D-008 Episodes, Difficulty and Scoring]] says "near" and "near and look-alike"; the exact rule (how near, which look-alikes) is not yet set.
- Episode 2 has only two divisors (÷3, ÷4), so "Levels 1–4 each use one divisor" ([[D-010 Game Code Foundations]]) does not fit it; its Level contents need a decision. Episode 3 fits the pattern; Episode 4 (Fact Families) also needs its own Level plan.
- The Android package name (`com.divirush.game`) and app version are working values.
- The game has been run on a PC only; it still needs a test on an Android phone (vibration, notch margins, sound).

## 2026-11-22

### Done

**Vault setup**
- Imported the source documents as notes: [[Chapter 1 - Introduction (Unrevised)]], [[Pre-Proposal - Division Duel (Final)]], [[Survey Tally (Final)]], [[Manuscript Outline - BSIT (Table of Contents)]] and [[Guidelines - Writing Chapters 1-3]].
- Sorted notes into `Final/`, `Guidelines/`, `Manuscript/`, `Templates/` and `attachments/`.
- Wrote `AGENTS.md` (with `CLAUDE.md` importing it): layout, note status, writing steps, commit rules and source conflicts.
- Set Obsidian options: attachments folder, new notes in `Manuscript/`, templates folder, links update on rename.
- Initialized this vault as the Sources repo (`dainty334/Sources`) with 5 commits on `main`. A `.gitignore` leaves out `.obsidian/workspace.json` and `.trash/`.

**Chapter I**
- Wrote [[Chapter 1 - Introduction (Revised Draft)]] following the BSIT outline and the Chapters 1–3 guide.
- Addressed the adviser comments in the unrevised draft: removed the tools sentence from Scope, removed the repeated users line from Limitations, and added a placeholder for the specific excluded topics.
- Added an inverted-pyramid Project Context (global, national, local), four problems matched in order to four SMART objectives, and a Bibliography.
- Verified five sources from 2020–2026 (APA 7): DepEd MATATAG FAQ (2024), TIMSS 2019 (Mullis et al., 2020), PISA 2022 Philippines (OECD, 2023), UNESCO GEM Report (2023), Wang et al. (2022).
- Exported the chapter to Word: `Manuscript/Chapter 1 - Introduction (Revised).docx` (10 pages).

**Second-brain structure**
- Added `Decisions/` with D-001 to D-005 settled and [[D-006 Survey Evidence for Division]] open. These replace the conflict list in `AGENTS.md`.
- Added [[Game Spec]] in `Design/` as the single source of truth for game behaviour, with undecided values marked OPEN.
- Added `Sources/` with one verified note per Chapter I reference.
- Added `Decision` and `Source` templates, and described the new folders and statuses in `AGENTS.md`.

**Vault tooling**
- Saved the Chapter I prompt rules as [[Writing Rules]] for all chapters.
- Added `tools/build-docx.js` (Word export in the D-005 format) and `tools/check-vault.js` (links, frontmatter, decisions, verified citations, read-only `Final/`).
- Added a versioned pre-commit hook in `.githooks/` that runs the check. Tested: it catches bad status, broken links, unverified citations, out-of-range years and staged `Final/` edits.

**Chapter I placeholders**
- Filled 6 of the 11 placeholders: school location, learning setting, survey grade levels, items per level (10), division range (divisors and quotients 1–10), and excluded topics.
- Based the division range on the DepEd MATATAG Mathematics curriculum guide and added [[Department of Education (n.d.) - MATATAG Mathematics Curriculum Guide]] to `Sources/` and the Bibliography.
- Recorded the range and level length as [[D-007 Division Range and Level Length]] and updated [[Game Spec]].

**Episodes and game rules**
- Settled [[D-008 Episodes, Difficulty and Scoring]]: four division-fact Episodes (Easy Facts, Middle Facts, Hard Facts, Fact Families), each with Easy, Medium and Hard Difficulties of five Levels (60 Levels). It supersedes the level structure in [[D-003 Gameplay Design]].
- Set the Difficulty table (3 or 4 bubbles; 15 s, 10 s and 7 s timers), Star pass rule (8, 9, 10 correct), unlocking, time-out, points with speed and streak bonuses, per-Level best saves, and game feel.
- Started the glossary [[CONTEXT]] and pointed to it from `AGENTS.md`.
- Rewrote [[Game Spec]] and Chapter I Purpose, Objectives and Scope to match. Only the data file format is still OPEN.

**Chapter II**
- Saved [[Chapter II Writing Rules]] (2015–2026 sources, 30+ sources, 10+ pages).
- Verified 38 sources by opening each one, recorded in [[Chapter II Source Matrix]]: 33 dated 2015–2026 and 5 undated product pages or reports.
- Built [[Related Projects Comparison]] with 6 apps, including the Philippine Mathplus apps.
- Drafted [[Chapter II Draft 2026-11-22]]: about 5,330 words; the body fills 20 Word pages. Anchor theory: retrieval practice.
- Started [[Open Questions]] with a Chapter II section.
- Saved [[Chapter II Draft 2026-11-22 v2]] with three related projects (Times Tables Rock Stars, XtraMath, Mathplus) and [[Related Projects Comparison 2026-11-22 v2]]. v2 cites 34 sources, 30 of them dated 2015–2026; the body fills 19 Word pages.
- Saved [[Chapter II Draft 2026-11-22 v3]]: 1–2 sentences per cited source, body about 3,130 words on pages 1–13 (10–15 page rule). Added the amendment to [[Chapter II Writing Rules]].
- Saved [[Chapter II Draft 2026-11-22 v4]]: only the outline's two sections, no subsection headings; body on pages 1–12.
- Tooling: the vault check reads `source_years` per note and accepts a `source-matrix` note; the Word export now builds tables and leaves APA brackets in the bibliography unhighlighted.

**Game repo** (`D:\LAMBERTO\divi-rush`, `dainty334/DiviRush`)
- Added a project guide and project settings in two commits on `main` (`98334ce`, `f49ba2e`). The settings give access to this vault and turn off co-author lines.

### Decided

- **Title:** DIVIRUSH: An Adaptive Quick-Tap Educational Game for Enhancing Grade 4 Learner's Division Fact Recall. The pre-proposal title *Division Duel* is superseded.
- **Language:** GDScript.
- **Gameplay:** quick-tap answers with a countdown timer, running score and saved best score/time, across 15 levels: Easy (1–5), Medium (6–10), Hard (11–15). Harder levels unlock by performance rules.
- **Chapter I:** no development tools listed in Scope; only topic-neutral survey items used as local evidence; APA 7; completion period November–December 2026.
- **Manuscript format:** US Letter, 1.5 in left margin, 1 in top/right/bottom, Times New Roman 12 pt, double-spaced.
- **Commits:** rules for both repos are in `AGENTS.md` under "Git commits".

### Open

- Chapters I and II are accepted for now. Both will be revised later after adviser review; use [[Chapter 1 - Introduction (Revised Draft)]] and [[Chapter II Draft 2026-11-22 v4]] as the current versions.

- Fill the 5 remaining placeholders in [[Chapter 1 - Introduction (Revised Draft)]]: dated observation, survey date, selection method, and local evidence for Problems 1 and 4.
- Survey conflict: [[Survey Tally (Final)]] asks about reading comprehension, so there is no local evidence yet for division difficulty.
- Tell the adviser that the 15-level, three-stage structure is now four Episodes with three Difficulties each.
- Tune the 15 s, 10 s and 7 s timers in the tryout with Grade 4 learners.
- Chapter II: confirm the anchor theory with the adviser, add the 6 screenshots, and work through [[Open Questions]]. Chapters III–IV are not started.
- Neither repo is pushed to GitHub yet.
