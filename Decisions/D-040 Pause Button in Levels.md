---
id: D-040
title: "Pause Button in Levels"
project: DIVIRUSH
type: decision
status: settled
raised: 2026-12-17
decided: 2026-12-17
tags: [divirush, decision, game-design, game-code, revision]
---

# D-040 Pause Button in Levels

## Question

The researcher saw that the Back button on the Play screen is not needed once a Level starts, and asked to "replace it with a Pause screen, not a back track though, apply to all levels, on the pause screen, there should be a resume, restart, levels, and settings, use Icons for more good UI". This changes [[D-015 Pause When the App Leaves the Screen]], which said there is no Pause button.

## Decision

- **Pause button:** in every Level (the division-fact Levels and the Words Levels of [[D-038 Division Words Episode]]), the top-left button is a Pause button with two dark bars, in the Back button's place and with the same look. There is no Back button during a Level.
- **Android Back:** pauses the Level too, instead of leaving it. On the Paused card, Android Back goes back from Settings to the four buttons, or resumes.
- **Paused card:** the same card as when the app leaves the screen (D-015), now with four buttons, each with an icon: **Resume** (green, play arrow), **Restart** (yellow, round arrow), **Levels** (white, four small Level cards) and **Settings** (grey-blue, gear).
- **Settings on the card:** Settings turns the card into the same switches as the Settings screen (Music, Sound effects, Vibration, Vinculum, Show solution) with a Back button, so the learner never leaves the Level. A new Vinculum choice redraws the item at once.
- **Time:** the timer and the wait between items stop while the card shows, as in D-015. Restart and Levels save nothing from the stopped play.
- **Words Levels:** Levels goes back to Words select; Restart plays the same Words Level again, shuffled. At the end of a Words Level, Back takes the Pause button's place again.

## Reason

During a timed Level, Back only ended the play without saving it, often by mistake. A Pause button gives the learner a safe stop with clear choices, and the icons make each choice easy to see for Grade 4 learners.

## Build order

Game first, then [[Game Spec]] (Core loop) and [[Chapter III - Draft]] (Part 4 text and flowchart).

**Applies to:** the game code in `D:\LAMBERTO\divi-rush` (`scripts/ui/pause_menu.gd`, `scripts/ui/settings_list.gd`, `scripts/screens/play_screen.gd`, `scripts/screens/words_screen.gd`).
