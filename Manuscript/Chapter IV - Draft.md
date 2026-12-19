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

### Object Modeling

This section presents the object models of DiviRush. Object modeling describes a system as a set of objects, each with its own data and the actions it can do, and shows how the objects work together. The section uses four kinds of Unified Modeling Language (UML) diagrams: a use case diagram, a class diagram, sequence diagrams, and activity diagrams.

#### Use Case Diagram

This section presents the use case diagram of DiviRush. The learner is the only user of the game, because the game has no teacher account and keeps its data only on the learner's phone; the teacher checks the item bank outside the game. Figure 12 shows the ten things the learner can do in the game.

![[chapter-iv-img04-use-case.png|540]]

*Figure 12. Use Case Diagram of DiviRush*

The learner creates a profile with a nickname and a buddy on the first start and can change it later on the Profile screen. The learner views the How to Play lessons, plays a Words level of Episode 1, and plays a fact level of Episodes 2 to 5. When an answer is wrong and the "Show solution" switch is on, the learner sees how to solve the missed item on the "How to solve it" card. The learner can pause a level, view the trophies and records, change the settings, and exit the game through the "Leave DiviRush?" card.

#### Class Diagram

This section presents the class diagram of DiviRush. Each box in Figure 13 is a GDScript class of the game: the top part holds the class name, the middle part holds its main data, and the bottom part holds its main functions. A line between two boxes shows that one class uses the other.

![[chapter-iv-img05-class-diagram.png|540]]

*Figure 13. Class Diagram of DiviRush*

Three classes are autoloads, which Godot loads once when the game starts and keeps for the whole play. Game holds the five episodes and the chosen episode, difficulty, and level, and changes the screen with go_to(). Save holds the progress, records, profile, and settings, and writes them to the phone through SaveStore. Audio plays the music and the sound effects. Every screen script extends ScreenBase, which adds the shared header and the hint line and goes back to the screen before.

EpisodeData, LevelData, and DivisionItem hold the item bank: an episode has levels, and a level has division items. During a fact level the Play screen uses LevelRun, which keeps the 10 shuffled items, the score, the correct answers, and the streak, and uses StarRules to count the stars. During a Words level the Words screen uses WordsRun, which keeps the 5 questions from WordsQuestions and the number right. WorkedSolution builds the steps on the "How to solve it" card from a division item. Progress keeps the bests, Records keeps the counts of play, Profile keeps the nickname and buddy, and Trophies checks the goals and gives the trophies earned. Two small helper classes, Scoring and WrongAnswers, are left out of the diagram so that it stays readable.

#### Sequence Diagrams

This section presents three sequence diagrams of DiviRush. A sequence diagram shows the messages between the learner and the parts of the game in the order they happen, from top to bottom. A solid arrow is a call, a dashed arrow is a reply, and a box marked "loop" holds the messages that repeat.

Figure 14 shows the start of the game. The Start-up Menu loads the saved data. After Tap to Start, it opens the Main Menu when a nickname is saved, or the Welcome screen when none is saved. On the Welcome screen the learner enters a nickname and picks a buddy, Save keeps the profile, and the How to Play lessons open before the Main Menu.

![[chapter-iv-img06-sequence-startup.png|540]]

*Figure 14. Sequence Diagram of Starting the Game*

Figure 15 shows a fact level. The Play screen starts a new LevelRun with 10 shuffled items. For each item, LevelRun gives the item and the answer choices, the timer starts, and the learner taps a bubble. The Play screen sends the answer with submit_answer(), and LevelRun replies with right or wrong and the points. The learner then sees the feedback, or the "How to solve it" card after a wrong answer when the switch is on. After the tenth item, Save keeps the bests and gives any new trophies with record_result(), and the Level End screen shows the stars, the score, and the time.

![[chapter-iv-img07-sequence-fact-level.png|540]]

*Figure 15. Sequence Diagram of Playing a Fact Level*

Figure 16 shows a Words level. The Words screen starts a new WordsRun with 5 shuffled questions. For each question, the learner taps an answer, WordsRun checks it with submit(), and the screen turns the tapped button red and the right one green when the answer is wrong. After the fifth question, Save keeps the best result and gives any new trophies with record_words(), and the screen shows the number right, such as "4 of 5 right".

![[chapter-iv-img08-sequence-words-level.png|540]]

*Figure 16. Sequence Diagram of Playing a Words Level*

#### Activity Diagrams

This section presents three activity diagrams of DiviRush. An activity diagram shows the steps of a task and the choices along the way. A filled circle is the start, a rounded box is a step, a diamond is a choice or the place where paths join, and a circle with a dot is the end. The Paused card is left out of these diagrams, because pausing stops a step for a time but does not change its path.

Figure 17 shows the flow of the whole game. After the Start-up Menu, a learner without a saved nickname enters a nickname and a buddy and views the lessons before the Main Menu. From the Main Menu the learner plays a level or opens the lessons, trophies, settings, or profile, and each returns to the Main Menu. Tapping Exit opens the "Leave DiviRush?" card; Stay returns to the Main Menu, and Exit saves the data and closes the game.

![[chapter-iv-img09-activity-app.png|540]]

*Figure 17. Activity Diagram of DiviRush*

Figure 18 shows the steps of a fact level. Each item starts the timer. A correct tap in time adds the points. A wrong tap or a time-out shows the correct answer in green, and the "How to solve it" card follows when the "Show solution" switch is on. After 10 items the game counts the stars and saves the bests, opens the next level when 8 or more are correct, and shows the Level End screen.

![[chapter-iv-img10-activity-fact-level.png|540]]

*Figure 18. Activity Diagram of Playing a Fact Level*

Figure 19 shows the steps of a Words level. Each of the 5 questions waits for a tap with no timer. A right answer turns green and counts as one right, while a wrong answer turns red and the right one turns green. After the fifth question the game saves the best result. When 4 or more are right, it opens the next Words level, or Episode 2 after Words Hard, and then shows the result.

![[chapter-iv-img11-activity-words-level.png|540]]

*Figure 19. Activity Diagram of Playing a Words Level*

### Risk Assessment/Analysis

This section presents the risk assessment of DiviRush, which names the risks that may happen when the game is installed and used in the study, and the ways to deal with each one. Each risk has a category, a probability, an impact, and its Risk Mitigation, Monitoring, and Management (RMMM). The probability is the researcher's estimate of how often the risk may happen during the study, and the impact is how much harm it brings when it happens, from 1 for the most harm to 4 for the least.

*Table 18. Risk Assessment/Analysis*

| Risk | Category | Probability | Impact | RMMM |
| --- | --- | --- | --- | --- |
| Lost progress after the game is uninstalled or its app data is cleared | TE | 10% | 2 | Mitigation: the learners and the teacher are told not to uninstall the game or clear its data during the study. Monitoring: the Stars and Levels passed on the Profile screen are checked at each session. Management: the game is installed again and the learner starts from the beginning. |
| Not enough storage space to install the game | TE | 10% | 3 | Mitigation: the free space is checked before the game, about 65 MB, is installed. Monitoring: Android shows a message when the installation fails. Management: unused files are removed, or the game is installed on another phone. |
| Android version older than 7.0 | TE | 5% | 3 | Mitigation: the Android version is checked in the phone's settings before the installation. Monitoring: the installation is refused on an older phone. Management: the learner uses another phone. |
| Slow or lagging game on a low-cost phone | TE | 10% | 3 | Mitigation: the game uses the light Compatibility renderer, and other apps are closed before playing. Monitoring: the researcher watches the play during the tryout. Management: the game is restarted; the bests are already saved after each level. |
| The game is left in the middle of a level by a call, a message, or a low battery | TE | 15% | 4 | Mitigation: the game pauses the level when it leaves the screen and saves when it goes to the background. Monitoring: the Paused card shows when the learner comes back. Management: the learner taps Resume or Restart. |
| Broken save file | TE | 5% | 2 | Mitigation: only the game writes the save file, in its own private folder on the phone. Monitoring: the game starts with no nickname or progress. Management: the game makes a new save file, and the learner starts again. |
| Harmful file or virus on the phone | TE | 5% | 3 | Mitigation: the game is installed only from the researcher's APK file and needs no internet connection. Monitoring: the phone's own security scan. Management: the harmful file is removed, and the game is installed again. |
| Wrong answer in the item bank | PG | 5% | 2 | Mitigation: automated tests check every item, and the teacher checks the items. Monitoring: the learners and the teacher report an item that looks wrong. Management: the researcher fixes the item and gives a new APK file. |
| Two learners share one phone and one profile | PG | 15% | 3 | Mitigation: one learner plays on one phone during each session. Monitoring: the nickname on the Profile pill is checked before play. Management: the learner plays on another phone. |
| Fewer than 40 learners take the tryout and the survey | PS | 10% | 3 | Mitigation: the tryout is set on a regular class day with the teacher. Monitoring: the attendance is checked at each session. Management: a second session is held for the absent learners. |

Legend:

Category: TE – Technical Risk; PG – Program Risk; PS – Project Size Risk

Impact: 1 – Catastrophic; 2 – Critical; 3 – Marginal; 4 – Negligible

Table 18 shows ten risks of DiviRush. Seven are technical risks of the phone and the game, two are program risks of the content and the way the game is played, and one is a project size risk of the number of learners. The probabilities range from 5% to 15%, and the impacts from 2 to 4. No risk is catastrophic, because the game works offline, asks for no internet access, and keeps all its data on the phone. The most critical risks are the loss of the saved progress and a wrong item in the item bank, so the saved progress is checked at each session and every item is checked by the tests and by the teacher.

## Design

This section presents the design of DiviRush: the forms and reports of its user interface, the design of its saved data, and its system architecture.

### Output and User-Interface Design

This section presents the screens of DiviRush as the learner sees them on an Android phone. The screens are shown in the order of the functional decomposition diagram in Figure 11.

#### Forms

This section presents the forms of DiviRush, the screens where the learner gives input to the game by tapping or typing.

Figure 20 shows the Start-up Menu, the first screen of the game. It shows the DiviRush logo, the words "Quick-tap division!", and "Tap to Start". A tap anywhere opens the Main Menu, or the Welcome screen on the first start.

![[chapter-iv-screen01-start-up-menu.png|220]]

*Figure 20. Start-up Menu*

Figure 21 shows the Welcome screen, which shows only on the first start. Ana and Migo greet the learner, who types a nickname and picks a buddy: Ana, Migo, or Both. The line under the box asks for a nickname, not the learner's full name. Next saves the profile and opens the How to Play lessons.

![[chapter-iv-screen02-welcome.png|220]]

*Figure 21. Welcome Screen*

Figure 22 shows the Main Menu. The profile pill at the top left shows the buddy's face, the nickname, and the featured trophy. The buddy stands in the middle and talks in a speech bubble when tapped. The green Play button opens Episode Select, and the bar at the bottom opens How to Play, Trophies, Settings, and Exit.

![[chapter-iv-screen03-main-menu.png|220]]

*Figure 22. Main Menu*

Figure 23 shows the Profile screen. The learner changes the nickname with the pencil button and the buddy with the three cards. The screen also shows the stars of 180, the trophies of 29, and the levels passed of 60, and the featured trophy, which the learner can change with a tap.

![[chapter-iv-screen04-profile.png|220]]

*Figure 23. Profile*

Figure 24 shows one of the eight How to Play lessons. Each lesson has a picture and a line said by the buddy, and the arrows at the bottom turn the pages.

![[chapter-iv-screen05-how-to-play.png|220]]

*Figure 24. How to Play*

Figure 25 shows the Settings screen with five switches: Music, Sound effects, Vibration, Vinculum, and Show solution. Each switch is saved when it is tapped, and Done returns to the Main Menu.

![[chapter-iv-screen06-settings.png|220]]

*Figure 25. Settings*

Figure 26 shows Episode Select with the five episodes. Each card shows the episode's name and the divisions it covers. An open episode shows its stars, or its passed Words levels for Episode 1, and a locked episode shows a lock.

![[chapter-iv-screen07-episode-select.png|220]]

*Figure 26. Episode Select*

Figure 27 shows Words Select, the three levels of Episode 1, Division Words. Each card shows its number of questions and choices and that it has no timer. Words Medium and Words Hard stay locked until the level before is passed.

![[chapter-iv-screen08-words-select.png|220]]

*Figure 27. Words Select*

Figure 28 shows a question on the Words screen. The card shows a division and asks for the name of one of its numbers, and the learner taps one of the wide answer buttons. The top shows the question number of 5, and the Pause button is at the top left.

![[chapter-iv-screen09-words-easy.png|220]]

*Figure 28. Words Screen*

Figure 29 shows Difficulty Select for Episode 2. Each card shows the number of bubbles and the seconds per item, and the stars earned. Medium and Hard stay locked until the difficulty before is passed.

![[chapter-iv-screen10-difficulty-select.png|220]]

*Figure 29. Difficulty Select*

Figure 30 shows Level Select with the five levels of one difficulty. Each card shows the level number, the division it practices, such as ÷2 or Mix, and its best stars. A locked level shows a lock.

![[chapter-iv-screen11-level-select.png|220]]

*Figure 30. Level Select*

Figure 31 shows the Play screen. The top shows the Pause button, the episode, difficulty, and level, and the score. Under them are ten dots for the ten items, the item number, and the timer bar with the seconds left. The item card shows the division, and the learner taps the bubble with the answer.

![[chapter-iv-screen12-play.png|220]]

*Figure 31. Play Screen*

Figure 32 shows the "How to solve it" card, which takes the place of the bubbles after a wrong answer when Show solution is on. It shows the long division steps, the multiplication check, and the answer, and Next goes on to the next item.

![[chapter-iv-screen13-play-solution.png|220]]

*Figure 32. How to Solve It Card*

Figure 33 shows the Paused card over a level. The item and the bubbles are hidden while the card shows. Resume goes on with the level, Restart starts it again, Levels returns to Level Select, and Settings shows the switches on the card.

![[chapter-iv-screen14-play-paused.png|220]]

*Figure 33. Paused Card*

Figure 34 shows the "Leave DiviRush?" card, which opens from Exit on the Main Menu. Stay closes the card, and Exit saves the data and closes the game.

![[chapter-iv-screen15-exit-confirm.png|220]]

*Figure 34. Leave DiviRush? Card*

#### Reports

This section presents the reports of DiviRush, the screens that show the learner's results. The game prints no paper reports; these screens show the results on the phone.

Figure 35 shows the Level End screen after a fact level. It shows "Level passed!" or "Try again!", the stars, the number correct of 10, the score, the time, and the best score and time. "New best!" shows when a best is beaten, and a banner shows each trophy earned. Next Level, Play again, and Levels lead on.

![[chapter-iv-screen16-level-end.png|220]]

*Figure 35. Level End*

Figure 36 shows the result of a Words level. It shows "Words passed!" or "Try again!", the number right of 5, and a banner for each trophy earned, with Next Level, Play again, and Words.

![[chapter-iv-screen17-words-end.png|220]]

*Figure 36. Words Result*

Figure 37 shows the Trophies tab. It shows how many of the 29 trophies are earned and 12 trophies on each page, with the arrows at the bottom to turn the pages. An earned trophy shows its picture in colour, and one not yet earned is grey with a small lock.

![[chapter-iv-screen18-trophies.png|220]]

*Figure 37. Trophies*

Figure 38 shows the card of a trophy, which opens when a trophy is tapped. It shows the trophy's name, picture, and goal, and the day it was earned, or how far along the learner is for one not yet earned.

![[chapter-iv-screen19-trophy-card.png|220]]

*Figure 38. Trophy Card*

Figure 39 shows the Records tab. Six tiles show the stars of 180, the levels passed of 60, the levels played, the right answers, the best streak, and the time played. Under them, a bar for each of Episodes 2 to 5 shows its stars of 45.

![[chapter-iv-screen20-records.png|220]]

*Figure 39. Records*

### Data Design

This section presents the data design of DiviRush. The game uses no database and no server. It keeps all its data in one save file, `user://save.cfg`, in the game's own private folder on the phone. The file is a Godot ConfigFile, a plain text file in sections, and the game writes it after each level, after each change of a setting or the profile, and when the game goes to the background.

Figure 40 shows the parts of the save file and how they connect. The save file holds one profile, one set of settings, and one set of records, a best for each fact level played, up to 60, and a best for each Words level played, up to 3. The records hold each trophy earned, up to 29, with the day it was earned.

![[chapter-iv-img12-entity-relationship.png|540]]

*Figure 40. Entity Relationship Diagram of the Save File*

Table 19 presents the data dictionary of the save file. Each row is one value in the file, with its section, its type, and what it keeps.

*Table 19. Data Dictionary of the Save File*

| Section | Key | Type | Description |
| --- | --- | --- | --- |
| meta | version | Integer | The layout of the save file, now 6; older files still load |
| profile | nickname | Text | The learner's nickname, up to 12 letters, numbers, or spaces |
| profile | buddy | Text | The buddy: Ana, Migo, or Both |
| profile | featured | Text | The featured trophy's id, such as first_star, or empty for none |
| settings | music, sfx, vibration, vinculum, solution | True or false | The five Settings switches; all are on at the start |
| records | levels_played | Integer | The number of levels played |
| records | correct_total | Integer | The number of right answers in all levels |
| records | best_streak | Integer | The most right answers in a row in one level |
| records | seconds_played | Decimal | The time played, in seconds |
| records | trophies | List of text | The trophies earned |
| records | trophy_dates | Pairs of text | The day each trophy was earned |
| records | failed_levels | List of text | The levels played but not yet passed |
| records | comebacks | Integer | The levels passed after a try that did not pass |
| records | days_played, last_day | Integer, text | The number of days the game was played and the last of those days |
| records | run_streak, best_run_streak | Integer | The right answers in a row across levels, now and at best |
| one section per fact level, such as e1_easy_l3 | stars, score, time | Integer, integer, decimal | The best stars (0 to 3), the best score, and the best time in seconds of that level |
| words | easy, medium, hard | Integer | The most right answers (0 to 5) in each Words level |

The name of a fact level's section joins its episode, difficulty, and level. The episodes in these names are counted from the fact episodes, so e1 is Episode 2, Easy Facts, in the game.

### System Architecture

This section presents the system architecture of DiviRush, which covers its network model, network topology, and security.

#### Network Model and Topology

DiviRush uses no network. It runs on one Android phone, needs no internet connection, and does not ask for the internet permission, so no network model or network topology applies. Each phone keeps its own copy of the game and its own save file, and the phones do not share any data.

#### Security

DiviRush keeps the learner's data safe in three ways. First, the save file is kept in the game's private folder, where other apps on the phone cannot read it. Second, the game has no accounts and no passwords, and it keeps only a nickname; the Welcome screen asks for a nickname, not the learner's full name. Third, no data leaves the phone, because the game sends nothing over the internet.

## Development

This section presents the development of DiviRush: the software, hardware, and program specification, the programming environment, and the deployment of the game.

### Software, Hardware, and Program Specification

This section presents the tools and the program of DiviRush. The software and hardware used to build the game are described in Chapter III, and Table 1 compares the development computer with the target devices. In short, the game was built on a Windows 11 computer with Godot Engine 4.7.2 and written in GDScript in Visual Studio Code. It was tested with Godot Unit Test (GUT) 9.7.1 and exported to Android with OpenJDK 17 and the Android SDK, and its changes were kept with Git and GitHub. Its pictures were drawn by a GDScript tool of the project, `tools/build_art.gd`, which saves each picture as a Scalable Vector Graphics (SVG) drawing and a Portable Network Graphics (PNG) sprite sheet; the sprite sheets can be edited in Piskel or Clip Studio Paint.

Table 20 presents the program specification of DiviRush. The program is split into groups of files, and each group has one job.

*Table 20. Program Specification*

| Group | Folder | Files | What it does |
| --- | --- | --- | --- |
| Autoloads | `scripts/autoloads/` | 3 GDScript files | Load once when the game starts and stay for the whole play: Game changes the screens and holds the chosen episode, difficulty, and level; Save keeps and writes the saved data; Audio plays the music and the sound effects |
| Screens | `scripts/screens/` and `scenes/screens/` | 14 GDScript files and 14 scenes | One script and one scene for each screen, from the Start-up Menu to Level End |
| Rules | `scripts/rules/` | 14 GDScript files | The rules of the game, apart from the screens: the timer and points of a level, the stars, the trophies, the progress, the records, the profile, the Words questions, the worked solutions, and the save file |
| User interface parts | `scripts/ui/` | 21 GDScript files | The parts that the screens share, such as the answer bubbles, the timer bar, the progress dots, the buddies, the Paused card, the "How to solve it" card, and the colours and buttons of the game |
| Data types | `scripts/resources/` | 3 GDScript files | The shapes of the item bank data: an episode, a level, and a division item |
| Item bank | `resources/episodes/` | 4 resource files | The division items of the four fact episodes, Episodes 2 to 5 |
| Assets | `assets/` | Pictures, sounds, and one font | The sprites of the buddies, bubbles, stars, and trophies, the music and sound effects, and the Fredoka font |
| Tests | `tests/unit/` | 31 GDScript files | The GUT tests that check the rules and play the screens |

### Programming Environment

This section presents the programming environment of DiviRush. The front end is the part of the game the learner sees and taps. It was built as Godot scenes, one for each screen, with GDScript files that draw the screens and answer the learner's taps. The screens use the Compatibility renderer, so they run on phones that support OpenGL ES 3.0.

DiviRush has no back end. It uses no server, no database, and no internet connection. The work that a back end would do, such as checking the answers and keeping the progress, is done by the rules and autoloads inside the game on the phone, and the data is kept in one save file, as the Data Design section explains.

### Deployment Diagram

This section presents the deployment diagram of DiviRush. A deployment diagram shows the devices of a system and the parts that run on each one. Figure 41 shows the two devices of DiviRush.

![[chapter-iv-img13-deployment.png|540]]

*Figure 41. Deployment Diagram of DiviRush*

On the development computer, Godot Engine 4.7.2 holds the DiviRush project, GUT runs its tests, and OpenJDK 17 and the Android SDK export the project as a signed APK file of about 65 MB. The APK is installed on an Android phone or tablet with Android 7.0 or later. There the game runs as the app com.divirush.game, version 0.1.0, on the Godot runtime with the Compatibility renderer. The app uses the touchscreen, the speaker, and the vibration of the device, and it keeps its save file, `user://save.cfg`, in its own private folder.

## Testing

This section presents the testing of DiviRush. The game was tested with Godot Unit Test (GUT) 9.7.1, a testing tool whose tests are written in GDScript (bitwes, n.d.). The tests are kept in 31 files in the `tests/unit/` folder of the project and run on the development computer without opening a window. On 20 December 2026, all 268 tests passed, with 13,533 checks. These tests check the rules and the screens of the game; how the game runs on the learners' phones will be checked during the tryout in Sprint 6.

### Unit Testing

This section presents the unit testing of DiviRush. A unit test checks one part of the program alone, such as the points of one answer or the stars of one level. Table 21 presents the six groups of unit tests, which check the rules of the game apart from its screens.

*Table 21. Unit Test Groups*

| Group | Test files | Tests | What the tests check |
| --- | --- | --- | --- |
| Item banks | 6 | 48 | Each fact episode has 5 levels of 10 items, every item has a right answer, and the wrong answers of Easy, Medium, and Hard follow their rules, including the missing-number items of Episode 5 |
| Level rules | 3 | 26 | The answers, time-outs, points, and streak of one play of a level, and the stars: 8 of 10 correct earns 1 star, 9 earns 2, 10 earns 3, and fewer than 8 does not pass |
| Progress and saving | 3 | 25 | The opening of the next level, difficulty, and episode, the keeping of the bests, the nickname and buddy rules, and the saving of the data so that it is still there after the game is closed |
| Trophies and records | 2 | 26 | The goals of the 29 trophies, the day each is earned, the featured trophy, and the counts of the records |
| Words levels | 1 | 18 | The 15 questions of Episode 1, the pass mark of 4 of 5 right, the opening of the next Words level and of Episode 2, and the saving of the best result |
| Worked solutions | 1 | 10 | The steps on the "How to solve it" card for each kind of item |
| Total | 16 | 153 | |

### Integration Testing

This section presents the integration testing of DiviRush. An integration test checks that parts of the program work together, such as a screen with the rules behind it or a whole episode with its item bank. Table 22 presents the five groups of integration tests.

*Table 22. Integration Test Groups*

| Group | Test files | Tests | What the tests check |
| --- | --- | --- | --- |
| Run-through of the game | 1 | 3 | Every level of every episode is played on every difficulty with the real item banks: every item offers the right bubbles, a perfect play passes each level, and passing the levels in order opens all of them |
| Play and Words screens | 5 | 42 | The Paused card, which keeps the time left and opens when the app leaves the screen or Android Back is pressed, the Words screen and its result, the item card with and without the vinculum, the text on the cards and bubbles, and the colours of the timer bar |
| Menus and profile screens | 5 | 44 | The Main Menu and its profile pill, the Welcome and Profile screens and the first-start path, the "Leave DiviRush?" card, the eight How to Play lessons, and the talking buddies |
| Trophies and Records screens | 1 | 12 | The Trophies and Records tabs, the pages of trophies, and the trophy card |
| Look and sound | 3 | 14 | The sky of each area and episode, the music tracks, and the sound effects |
| Total | 15 | 115 | |

Together, the unit and integration tests make up the 268 tests of the game.
