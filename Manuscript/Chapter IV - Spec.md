---
title: "Chapter IV – Methodology (Spec)"
project: DIVIRUSH
type: plan
status: draft
date_drafted: 2026-12-19
tags: [divirush, manuscript, chapter-4, plan]
---

# Chapter IV – Methodology (Spec)

This note plans the DiviRush Chapter IV before it is written. It lists every section, what each one says, where its facts come from, its figures and tables, and whether it can be written now or waits for a fact from the researcher. The chapter text itself will go in a separate draft note.

## Sources

- **Choices:** [[D-041 Chapter IV Method and Layout]] (Agile, object modeling, full BSIT outline, population).
- **Layout and style:** [[Chapter IV - Sample]] for the look of each section; [[Manuscript Outline - BSIT (Table of Contents)]] for which sections exist.
- **Writing rules:** [[Writing Rules]] and, for the technical parts, [[Chapter III - Portable Rules and Creation Guide]]. Every section and subsection opens with "This section".
- **Game facts:** [[Game Spec]], the game repo `D:\LAMBERTO\divi-rush` (scripts, tests, git history, `docs/screenshots`) and the decision notes.
- **Agreement:** Chapter IV must match [[Chapter 1 - Introduction (Revised Draft 2026-12-19)]], [[Chapter III - Draft]] and the game (D-035).

## Rules for this chapter

1. **Tense by status.** The game is built and checked by unit tests, so its development sprints are written in the past tense. The tryout with learners and the survey have not happened, so they use "will". Nothing says DiviRush improves learning.
2. **No repeat of Chapter III.** Hardware, software and device targets are described in Chapter III. Chapter IV refers to them and adds only what the outline asks for here (compatibility checking, relevance, specifications).
3. **Not applicable is said, not hidden.** Where DiviRush has no such part (database server, network, back end), the section states this in one or two sentences with the reason.
4. **Figures and tables** are numbered when the full manuscript is assembled. Each one is referred to in the text before it appears, and the caption matches the text.
5. **Editable sources** for every diagram are kept, as the Chapter III flowcharts are (`.drawio` beside each `.png` in `attachments/`).
6. **Do not copy the sample's facts or errors.** It is about another project.

## Sections

Status: **Ready** means it can be written from the vault and the game now. **Blocked** names the missing fact from [[Open Questions]] (Chapter IV – 2026-12-19, items 1–6).

| # | Section (outline order) | What it says | Figures and tables | Facts from | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Chapter opening and Agile method | What the chapter covers; why Agile; the sprints in which DiviRush was built | Figure: Agile cycle | D-041; git history | Ready |
| 2 | Environment – Locale | Baluan Elementary School, General Santos City; where the tryout will take place | Figure: school location map | Chapter I; researcher | Blocked (map and address detail) |
| 3 | Environment – Population of the Study | One whole Grade 4 section of at least 40 learners; survey count taken from the actual record | – | D-041 | Blocked (items 1, 2) |
| 4 | Environment – Organizational Chart/Profile | The school's structure down to the Grade 4 section | Figure: organizational chart | Researcher | Blocked (item 3) |
| 5 | Operational Feasibility – Fishbone Diagram | Causes of slow recall of basic division facts, grouped into Method, Materials and People | Figure(s): fishbone | Chapter I problems; D-006 observation | Ready |
| 6 | Operational Feasibility – Functional Decomposition Diagram | The game split into its functions: Start, Profile, Main Menu, Episodes, Levels, Play, Level End, Words, How to Play, Trophies, Records, Settings, Pause | Figure: functional decomposition | Game Spec; `scripts/screens/` | Ready |
| 7 | Technical Feasibility – Compatibility Checking | Development computer and Android targets, referring to Chapter III; how compatibility was and will be checked | Table: requirements | Chapter III; `export_presets.cfg` | Ready (the Android 7.0 install floor and Android 10 target stay as in Chapter III open decision 3) |
| 8 | Technical Feasibility – Relevance of the Technologies | Why Godot, GDScript, the Compatibility renderer and offline Android suit low-cost phones in the school | – | D-016; Chapter III citations | Ready |
| 9 | Schedule Feasibility – Gantt Chart | The sprints and the study tasks by month | Table or figure: Gantt chart | git history (2026-11-22 to 2026-12-17); researcher | Blocked (item 4: dates of planning, tryout, survey, defense) |
| 10 | Economic Feasibility – Cost and Benefit Analysis | The costs of making and using the game and its benefits to the school | Table: costs | Researcher | Blocked (item 5) |
| 11 | Economic Feasibility – Cost Recovery Scheme | How or whether costs are recovered; free for the school | – | Researcher | Blocked (item 5) |
| 12 | Requirements Modeling | One input, process, output, performance and control table per screen | Tables: one per screen (about 14) | Game Spec; `scripts/screens/` | Ready |
| 13 | Object Modeling – Use Case Diagram | The learner's use cases; the teacher outside the game | Figure: use case | Game Spec; Chapter III Peopleware | Ready |
| 14 | Object Modeling – Class Diagram | The main GDScript classes and how they connect (screens, rules, resources, autoloads) | Figure: class diagram | `scripts/` | Ready |
| 15 | Object Modeling – Sequence Diagrams | Startup and profile; playing a fact Level; playing a Words Level | Figures: 3 sequence diagrams | Game Spec; play and words scripts | Ready |
| 16 | Object Modeling – Activity Diagrams | Using the app; a fact Level; a Words Level | Figures: 3 activity diagrams | Chapter III flowcharts; Game Spec | Ready |
| 17 | Risk Assessment/Analysis | Risks with category, probability, impact and RMMM (for example, lost save on uninstall, low storage, older Android, device lag) | Table: risks | Chapter III Network; game behaviour | Ready |
| 18 | Design – Output and User-Interface Design (Forms) | Each screen with a screenshot and a short explanation | Figures: screenshots | game `docs/screenshots` | Ready |
| 19 | Design – Output and User-Interface Design (Reports) | The Level End result, My Records and Trophies as the game's reports | Figures: screenshots | game | Ready |
| 20 | Design – Data Design | No database; an entity relationship diagram of the saved data and a data dictionary of `user://save.cfg` | Figure: ERD; Table: data dictionary | `save_store.gd`, `profile.gd`, `records.gd` | Ready |
| 21 | Design – System Architecture | Network model and topology: not applicable, offline on one device; security: private app storage, no accounts | – | Chapter III Network | Ready |
| 22 | Development – Software, Hardware and Program Specification | Refers to Chapter III for software and hardware; program specification lists the script groups and what each does | Table: program specification | `scripts/` | Ready |
| 23 | Development – Programming Environment | Front end: Godot screens in GDScript; back end: not applicable (no server), only the save file | – | Chapter III | Ready |
| 24 | Development – Deployment Diagram | The APK on the Android device, the Godot runtime, the save file | Figure: deployment | `export_presets.cfg` | Ready |
| 25 | Development – Test Plan | The learner survey: parts, items, scale | Table: survey | Researcher or adviser | Blocked (item 6) |
| 26 | Testing – Unit Testing | GUT 9.7.1 unit tests of the rules (268 tests in 31 files on 2026-12-19) and what they check | Table: test groups | `tests/unit/` | Ready |
| 27 | Testing – Integration Testing | The run-through and screen tests that play the screens together | Table: test groups | `tests/unit/test_run_through.gd` and the screen tests | Ready |

## Sprints (from the game's git history)

These are the sprints for section 1 and the Gantt chart. The researcher confirms or changes the names and adds the dates of the study tasks.

| Sprint | Work | Dates in git |
| --- | --- | --- |
| 1 | Setup and planning: project, portrait layout, Android export, test tool, art style, font | 2026-11-22 |
| 2 | Screens and fact Episodes: every screen from Start to Level End, Episodes 2 to 5, wrong-answer rules, pause when the app leaves | 2026-11-22 |
| 3 | Look and sound: Main Menu, music and sound effects, skies, mascots Ana and Migo | 2026-11-23 to 2026-11-24 |
| 4 | Profile, Trophies and Records: Welcome and Profile screens, Trophy pages, Records, picture lessons | 2026-11-24 |
| 5 | Revisions: Division Words Episode, vinculum, Words Trophies, worked solution, Pause button | 2026-12-17 |
| 6 | Testing and tryout with learners | to be set (item 4) |

## Tickets

Each ticket is one piece of the draft, written in its own session from this spec. A ticket starts only when its blockers are done.

| Ticket | Sections | Blocked by |
| --- | --- | --- |
| T1 Opening and Agile | 1 | – (drafted 2026-12-19 in [[Chapter IV - Draft]]) |
| T2 Fishbone and functional decomposition | 5, 6 | – (drafted 2026-12-19) |
| T3 Technical feasibility | 7, 8 | – (drafted 2026-12-19) |
| T4 Requirements modeling tables | 12 | T2 (drafted 2026-12-19: Tables 2–17) |
| T5 Object modeling diagrams | 13–16 | T2 (drafted 2026-12-19: Figures 12–19) |
| T6 Risk assessment | 17 | – (drafted 2026-12-20: Table 18; estimates in open item 7) |
| T7 Design: forms, reports, data design, architecture | 18–21 | T4 (drafted 2026-12-20: Figures 20–40, Table 19) |
| T8 Development and deployment | 22–24 | T5 (drafted 2026-12-20: Table 20, Figure 41; open item 8) |
| T9 Testing | 26, 27 | – (drafted 2026-12-20: Tables 21–22) |
| T10 Environment | 2–4 | Open Questions items 1–3 |
| T11 Schedule and economic feasibility | 9–11 | Open Questions items 4, 5 |
| T12 Test plan | 25 | Open Questions item 6 |
| T13 Assemble, check and build Word file | all | T1–T12 |
