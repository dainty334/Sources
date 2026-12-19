---
title: "Chapter IV – Methodology (Draft)"
project: DIVIRUSH
status: draft
date_drafted: 2026-12-19
tags: [divirush, manuscript, chapter-4]
---

# CHAPTER IV

# METHODOLOGY

This chapter presents the methodology of DiviRush. It describes the environment of the study, the requirements specifications, the design, the development, and the testing of the game. It also explains the development method that the researcher used to build the game.

The researcher used the Agile development method to build DiviRush. Agile values working software and responding to change more than following a fixed plan (Beck et al., 2001). It also welcomes changing requirements, even late in development. This method fit the project because features were added after the first version of the game was built, such as the Division Words episode, the worked solution, and the Pause button.

In Agile work, a project is divided into sprints. A sprint is a fixed period of one month or less in which one part of the product is made (Schwaber & Sutherland, 2020). At the end of each sprint, the finished work is checked to decide what to change next. Figure 9 shows the five steps that the researcher repeated in each sprint of DiviRush: plan, design, develop, test, and review.

![[chapter-iv-img01-agile-sprint-cycle.png|540]]

*Figure 9. Agile Sprint Cycle of DiviRush*

In the plan step, the researcher chose the features of the sprint. In the design step, the researcher set the screens and rules of these features in the Game Spec, which is the document that describes how the game works. In the develop step, the researcher wrote the GDScript code and added the art and sounds. In the test step, the researcher ran the unit tests and played the game on the development computer. In the review step, the researcher checked the result against the Game Spec and listed the changes for the next sprint.

The researcher built DiviRush in five sprints, and a sixth sprint will test the game with learners. The following list presents the sprints.

- **Sprint 1 – Setup and Planning:** The researcher set up the Godot project for portrait phones, the Android export, the testing tool, the art style, and the font.
- **Sprint 2 – Screens and Fact Episodes:** The researcher built every screen from the Start-up Menu to the Level End screen, the four fact episodes with their levels, the rules for the wrong answer choices, and the pause when the game leaves the screen.
- **Sprint 3 – Look and Sound:** The researcher improved the Main Menu and added the music, the sound effects, the backgrounds, and the two buddies, Ana and Migo.
- **Sprint 4 – Profile, Trophies, and Records:** The researcher added the Welcome and Profile screens, the Trophies pages, My Records, and the picture lessons of How to Play.
- **Sprint 5 – Revisions:** The researcher added the Division Words episode, the vinculum, the Words trophies, the worked solution after a missed item, and the Pause button.
- **Sprint 6 – Testing and Tryout:** One Grade 4 section will play the game, and the learners will answer a survey. The researcher will then make the changes that the tryout shows are needed.

## Requirements Specification

This section describes the causes of the problem that DiviRush responds to and the functions that the game provides. It also explains the technical, schedule, and economic feasibility of the game, the requirements of each screen, the object models, and the risks.

### Operational Feasibility

This section explains whether DiviRush can work in the setting of its users. It presents the causes of the problem in a fishbone diagram and the functions of the game in a functional decomposition diagram.

#### Fishbone Diagram

This section presents the causes of the main problem of the study. Figure 10 shows the problem at the head of the diagram: Grade 4 learners recall basic division facts slowly. The causes are grouped into four categories: Method, Materials, People, and Environment. Each cause comes from the evidence reported in Chapter I.

![[chapter-iv-img02-fishbone.png|540]]

*Figure 10. Fishbone Diagram of Slow Recall of Basic Division Facts*

Under Method, practice relies on repeated drills without game elements, which may not hold the interest of the learners. The answers on paper are also checked only after the work is handed in. Under Materials, the textbook of the Department of Education and printed worksheets are the main materials for practice, and these worksheets cannot mark an answer as it is written.

Under People, the researcher observed in September 2026 that many learners counted on their fingers, and the Grade 4 Mathematics teacher stated that the learners cannot do division quickly. Learners may also lose interest in drills that repeat the same kind of item. Under Environment, learners have few chances for engaging division practice outside the classroom, although 27 of 33 parents reported that their child has a device for learning.

DiviRush responds to these causes. Its quick-tap levels add game elements to practice, it marks each answer at once, and it can be played at home on an Android phone or tablet.

#### Functional Decomposition Diagram

This section presents the functions of DiviRush and how they are divided. Figure 11 shows the game at the top level and its main functions below it, from the Start-up Menu to Exit.

![[chapter-iv-img03-functional-decomposition.png|540]]

*Figure 11. Functional Decomposition Diagram of DiviRush*

The Start-up Menu opens the game, and the Profile function keeps the learner's nickname and buddy. A new learner enters these on the Welcome screen, and the Profile screen lets the learner change them and choose a featured trophy. The Play function leads to Episode Select. Episode 1, Division Words, has a Words Select screen and three Words levels. The four fact episodes each have a Difficulty Select screen, a Level Select screen, the Play screen, and the Level End screen. The Play screen shows the items, the timer, and the worked solution after a missed item, and its Pause button opens the Paused card.

The How to Play function shows eight picture lessons, and the last lesson lets the learner try one item without a timer. The Trophies function has two tabs, Trophies and Records. The Settings function turns the music, sound effects, vibration, vinculum, and worked solution on or off. The Exit function asks the learner to confirm, then saves the data and closes the game.

### Technical Feasibility

This section explains whether the technologies of DiviRush can build and run the game. It checks the compatibility of the hardware and software and explains why each technology suits the project. The hardware and software themselves are described in Chapter III.

#### Compatibility Checking (Hardware/Software and Other Technologies)

This section compares the requirements of DiviRush with the development computer and the target devices. Table 1 presents the development computer and the targets for the learners' devices, which come from Chapter III. In the table, GB means gigabytes, RAM means random access memory, MB means megabytes, and OpenGL ES means OpenGL for Embedded Systems.

*Table 1. Development Computer and Target Devices*

| Component | Development computer | Target device of the learner |
| --- | --- | --- |
| Operating system | Windows 11, 64-bit | Android 10 or later |
| Processor | Intel Core i5 | Arm processor, 32-bit or 64-bit |
| Memory | 16 GB of RAM | At least 2 GB of RAM |
| Graphics | Intel UHD Graphics 620 | Support for OpenGL ES 3.0 |
| Storage | 256 GB | At least 150 MB of free space |
| Input | Keyboard and mouse | Touchscreen |

The development computer was checked by building and testing the game on it. Godot Engine 4.7.2 ran on Windows 11, and it exported the game as an Android Package (APK) with Open Java Development Kit (OpenJDK) 17 and the Android Software Development Kit (SDK). On 19 December 2026, the 268 unit tests of the game ran on this computer, and all of them passed.

The target devices were checked against the game file. The APK contains versions of the game for both 32-bit and 64-bit Arm processors, so it fits either kind of processor. The game uses the Compatibility renderer, which needs OpenGL ES 3.0 on Android (Godot Engine, n.d.-g). The APK built on 17 December 2026 is about 65 MB, which is less than the 150 MB storage target. The exported file can be installed on Android 7.0 or later, so the Android 10 target is within its range.

These checks show that the game can be built and that its file fits the targets. They do not show how the game runs on the learners' phones and tablets. The game will be checked on the devices of the learners during the tryout in Sprint 6.

#### Relevance of the Technologies

This section explains why the selected technologies suit DiviRush and its users. Each technology answers a need of the learners or of the project.

Android was chosen because the learners will play at home on phones and tablets. In the survey reported in Chapter I, 27 of 33 parents said that their child has a smartphone, tablet, or computer for learning. The survey did not ask which of these devices run Android, so the tryout will show how many learners can use the game at home.

Godot Engine was chosen because it makes two-dimensional games and exports them to Android (Godot Engine, n.d.-d). Its Compatibility renderer suits low-end devices (Godot Engine, n.d.-e), which matters because the targets are low-cost phones with 2 GB of RAM. GDScript was chosen because it is the language built for Godot, so the rules and screens are written in one language (Godot Engine, n.d.-c).

The game works offline. It needs no internet connection, account, or server, so learners can play it at home without mobile data. Its saved data stays in one file on the device, as Chapter III explains.

### Requirements Modeling

This section presents the requirements of each screen of DiviRush. Each table lists five parts of one screen: the input is what the learner gives, the process is what the game does with it, the output is what the learner sees or hears, the performance is what the screen must do correctly, and the controls are the ways the learner acts on the screen. The screens follow the order of the functional decomposition diagram in Figure 11.

Table 2 presents the Start-up Menu, the first screen when the game opens.

*Table 2. Start-up Menu*

| Part | Description |
| --- | --- |
| Input | A tap anywhere on the screen, or the Android Back button |
| Process | Loads the saved data and checks whether a nickname is saved |
| Output | The DiviRush title and the "Tap to Start" prompt; then the Main Menu, or the Welcome screen for a new learner |
| Performance | Opens the Welcome screen only when no nickname is saved |
| Controls | Tap; Android Back opens the "Leave DiviRush?" card |

Table 3 presents the Welcome screen, which a new learner sees once.

*Table 3. Welcome Screen*

| Part | Description |
| --- | --- |
| Input | A nickname and a choice of buddy: Ana, Migo, or both |
| Process | Checks that the nickname has 1 to 12 letters, numbers, or spaces, then saves the profile |
| Output | Ana and Migo saying hello, the nickname box with the tip "Use a nickname, not your full name.", and the buddy choices; then the How to Play lessons |
| Performance | Keeps the Next button off until a valid nickname is typed; never asks for the learner's full name or gender |
| Controls | Tap; on-screen keyboard |

Table 4 presents the Main Menu, which leads to every part of the game.

*Table 4. Main Menu*

| Part | Description |
| --- | --- |
| Input | A tap on the Profile pill, the buddy, the Play button, or a button of the bottom bar |
| Process | Opens the chosen screen; picks the buddy's next line from the learner's progress |
| Output | The Profile pill, the talking buddy, the Play button, and the bottom bar with How to Play, Trophies, Settings, and Exit |
| Performance | Shows the buddy that the learner chose; each button opens its own screen |
| Controls | Tap |

Table 5 presents the Profile screen.

*Table 5. Profile Screen*

| Part | Description |
| --- | --- |
| Input | A new nickname, a new buddy, or a featured trophy |
| Process | Checks the new nickname and saves the changes when the learner taps Save |
| Output | The buddy's face, the nickname, the counts of stars, trophies, and levels passed, and the featured trophy |
| Performance | Saves nothing when the learner taps Cancel; offers only trophies that are already earned |
| Controls | Tap; on-screen keyboard |

Table 6 presents How to Play.

*Table 6. How to Play*

| Part | Description |
| --- | --- |
| Input | A tap on the arrows to turn the lessons, and a tap on an answer in the last lesson |
| Process | Shows one lesson at a time; checks the answer of the "Try it!" item |
| Output | Eight picture lessons taught by the buddy, numbered 1 of 8 to 8 of 8, ending with one practice item, 12 ÷ 3 |
| Performance | The practice item has no timer, can be tried until it is right, and is never saved |
| Controls | Tap |

Table 7 presents the Trophies screen.

*Table 7. Trophies Screen*

| Part | Description |
| --- | --- |
| Input | A tap on the Trophies or Records tab, or on a trophy |
| Process | Reads the earned trophies and the game records from the saved data |
| Output | The 29 trophies, grey until earned; the card of a tapped trophy with its goal and the day it was earned, or how far along the learner is; the records of stars, levels, correct answers, best streak, and time played |
| Performance | Shows records of gameplay only, not grades |
| Controls | Tap; swipe to turn the trophy pages |

Table 8 presents the Settings screen.

*Table 8. Settings Screen*

| Part | Description |
| --- | --- |
| Input | A tap on a switch |
| Process | Turns the chosen setting on or off and saves it |
| Output | Five switches: Music, Sound effects, Vibration, Vinculum, and Show solution |
| Performance | Each tap is saved at once and is kept after the game closes; Vinculum and Show solution are on for a new learner |
| Controls | Tap; Done returns to the Main Menu |

Table 9 presents the "Leave DiviRush?" card, which shows when the learner taps Exit.

*Table 9. "Leave DiviRush?" Card*

| Part | Description |
| --- | --- |
| Input | A tap on Stay or Exit |
| Process | Stay closes the card; Exit saves the data and closes the game |
| Output | The question "Leave DiviRush?", a green Stay button, and a pink Exit button |
| Performance | The game never closes without asking first |
| Controls | Tap; Android Back on the Start-up Menu opens the same card |

Table 10 presents Episode Select.

*Table 10. Episode Select*

| Part | Description |
| --- | --- |
| Input | A tap on an episode card |
| Process | Checks which episodes are open |
| Output | Five episode cards, Episode 1, Division Words, first; Episode 1 shows how many of its Words levels are passed |
| Performance | Only an open episode can be chosen; a closed one says how to open it |
| Controls | Tap; Back |

Table 11 presents Words Select, the screen of Episode 1.

*Table 11. Words Select*

| Part | Description |
| --- | --- |
| Input | A tap on a Words level card |
| Process | Checks which Words levels are open |
| Output | Three cards: Words Easy, Words Medium, and Words Hard, with a tick on each passed level |
| Performance | Words Medium opens after Words Easy is passed, and Words Hard after Words Medium |
| Controls | Tap; Back |

Table 12 presents the Words screen, where the learner answers the questions of a Words level.

*Table 12. Words Screen*

| Part | Description |
| --- | --- |
| Input | A tap on an answer button |
| Process | Shuffles the 5 questions, marks each answer, and counts the right answers |
| Output | One question at a time with wide answer buttons; a wrong button turns red and the right one green; at the end, the number right out of 5 and a banner for any trophy earned |
| Performance | 4 or 5 right passes the level; there is no timer and there are no points |
| Controls | Tap; the Pause button or Android Back opens the Paused card |

Table 13 presents Difficulty Select.

*Table 13. Difficulty Select*

| Part | Description |
| --- | --- |
| Input | A tap on Easy, Medium, or Hard |
| Process | Checks which difficulties of the episode are open |
| Output | The three difficulties of the chosen episode |
| Performance | Medium opens after Easy Level 5 is passed, and Hard after Medium Level 5 |
| Controls | Tap; Back |

Table 14 presents Level Select.

*Table 14. Level Select*

| Part | Description |
| --- | --- |
| Input | A tap on a level card |
| Process | Checks which levels are open and reads the best stars of each |
| Output | Five level cards, each with its label, such as ÷2 or Mix, and its best stars |
| Performance | A closed level says which level to pass to open it; any open level can be played again |
| Controls | Tap; Back |

Table 15 presents the Play screen, where the learner answers the 10 items of a level.

*Table 15. Play Screen*

| Part | Description |
| --- | --- |
| Input | A tap on an answer bubble |
| Process | Shuffles the 10 items, runs the timer of each item, marks each answer, and adds the points |
| Output | The item card, the answer bubbles, the timer bar, and the score; a red bubble for a wrong tap and the correct bubble in green; the "How to solve it" card after a miss when Show solution is on |
| Performance | The timer gives 15 seconds on Easy, 10 on Medium, and 7 on Hard; a time-out counts as wrong; the time on the "How to solve it" card is not counted |
| Controls | Tap; the Pause button or Android Back opens the Paused card |

Table 16 presents the Paused card, which shows when the learner pauses a level or leaves the game during one.

*Table 16. Paused Card*

| Part | Description |
| --- | --- |
| Input | A tap on Resume, Restart, Levels, or Settings |
| Process | Stops the timer; Resume continues the item, Restart starts the level again, Levels returns to Level Select or Words Select, and Settings shows the switches on the card |
| Output | The Paused card over the item, with four icon buttons |
| Performance | The item keeps its time left; Restart and Levels save nothing from the stopped play |
| Controls | Tap; Android Back resumes the level |

Table 17 presents the Level End screen.

*Table 17. Level End*

| Part | Description |
| --- | --- |
| Input | A tap on Next Level, Play again, or Levels |
| Process | Counts the stars from the correct answers, saves the best stars, score, and time, opens the next level after a pass, and checks for new trophies |
| Output | The stars, the score, and the time, "Level passed!" or "Try again!", "New best!" when a best is beaten, and a banner for any trophy earned |
| Performance | 8 of 10 correct earns 1 star, 9 earns 2, and 10 earns 3; fewer than 8 does not pass |
| Controls | Tap |
