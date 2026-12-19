---
title: "Chapter III – Technical Background (Draft)"
project: DIVIRUSH
status: draft
date_drafted: 2026-12-08
tags: [divirush, manuscript, chapter-3]
---

# CHAPTER III

# TECHNICAL BACKGROUND

This chapter presents the technical background of DiviRush. It explains the technicality of the project and the hardware, software, peopleware, and network that the project will use. It also describes how the proposed game will work, with flowcharts that show its screens and decisions.

## Technicality of the Project

This section explains the current way of practicing division and the proposed technical design of DiviRush. The proposed system will be a mobile game on Android for Grade 4 learners of Baluan Elementary School in General Santos City.

At present, Grade 4 Mathematics classes at the school are held face-to-face. As reported in Chapter I, learners practice division with the textbook of the Department of Education (DepEd) and printed worksheets. Digital devices are also present in many homes. In the survey of 33 parents, 27 (82%) reported that their child has a smartphone, tablet, or computer for learning. This result does not show how many of these devices run Android.

The current materials have a limit. Printed worksheets cannot show by themselves whether an answer is correct at the moment it is written. In September 2026, the researcher observed that Grade 4 learners answered basic division facts slowly and that many counted on their fingers. The Grade 4 Mathematics teacher also stated that the learners cannot do division quickly.

DiviRush will respond to this difficulty with short and timed practice on an Android phone or tablet. Each level will show 10 division items, and the learner will tap the bubble that holds the correct answer. The game will mark each answer at once, show the correct answer and how to solve the item after a mistake, and give points and stars. It will be adaptive because new levels, difficulties, and episodes will open only after the learner passes the earlier ones.

The proposed game will also have clear limits. It will be for one player, and it will have no user accounts, website, or teacher dashboard. It will cover basic division facts only, and it will not replace classroom lessons. Its scores and records will describe gameplay, not the learner's achievement in Mathematics.

The game will have five main components. The screens will show the menus, items, and results and will receive the learner's taps. The item bank will hold the division items of the four fact episodes. The questions of the Division Words episode will be part of the game rules. The game rules will control the timer, points, stars, trophies, and the opening of levels. The audio component will play the music and sound effects. The save component will keep the learner's profile, settings, and progress on the device.

## Details of the Technologies to Be Used

This section describes the hardware, software, peopleware, and network arrangements for the proposed system. It explains how each part will contribute to development and use.

### Hardware

This section presents the development computer and the proposed user-device targets. The following list presents the recorded components of the development computer, which the developer will use to create the game.

- **Processor:** Intel Core i5
- **Memory:** 16 gigabytes (GB) of random access memory (RAM)
- **Graphics:** Intel UHD Graphics 620 with 128 megabytes (MB)
- **Storage:** 256 GB
- **Operating system:** Windows 11, 64-bit

Learners will play DiviRush on an Android phone or tablet. The following list presents the targets for these devices. They remain targets until the game is tested on identified devices.

- **Operating system:** Android 10 or later
- **Processor:** Arm processor, 32-bit or 64-bit
- **Memory:** At least 2 GB of RAM
- **Graphics:** Support for OpenGL for Embedded Systems (OpenGL ES) 3.0
- **Storage:** At least 150 MB of free space
- **Input:** Touchscreen

The graphics target follows the game engine. A Godot game that uses the Compatibility renderer needs OpenGL ES 3.0 on Android (Godot Engine, n.d.-g).

### Software

This section explains the selected software and the role of each tool. The tools will run on the development computer with Windows 11, while the finished game will run on Android.

#### Development

This section explains the tools that will be used to program, test, and build DiviRush. Each tool has one main role in the project.

Godot Engine 4.7 will be the game engine. It will be used to build the screens, connect them to the game rules, and export the game to Android. It supports two-dimensional games and Android export (Godot Engine, n.d.-d). The project will use its Compatibility renderer, which suits low-end devices (Godot Engine, n.d.-e). The item bank will use Godot resources, which are containers for data (Godot Engine, n.d.-f). This design will allow new division items to be added without changing the code. Only the division items will use these resources.

GDScript will be the programming language. It will be used to write the rules for the timer, answers, points, stars, trophies, and saved data. It will also hold the 15 questions of the Division Words episode, so changing these questions will mean changing the code. It is a language built for Godot (Godot Engine, n.d.-c). Its output will be the script files of the game.

Visual Studio Code will be the code editor. It will be used to write and edit the GDScript files. It is a source code editor (Microsoft, 2026).

Open Java Development Kit (OpenJDK) 17 and the Android Software Development Kit (SDK) with Build-Tools 36 will be the build tools. Godot needs both to export a game to Android (Godot Engine, n.d.-a). Their output will be a signed Android Package (APK), which is the file that installs the game. Android requires an APK to be signed before it can be installed (Android Developers, 2026a).

Godot Unit Test (GUT) 9.7.1 will be the testing tool. It will be used to check the game rules, such as the points and the opening of levels. It is a unit testing framework for Godot, and its tests are written in GDScript (bitwes, n.d.). Its output will be a list of passed and failed tests.

Git and GitHub will be the version control tools. Git tracks changes to files, and GitHub hosts Git projects online (GitHub, n.d.). They will be used to record each change in the project and keep an online copy of the project files.

#### Editing Software

This section explains the tools that will be used to create the pictures of DiviRush. These tools will prepare the art before it is placed in Godot.

Piskel will be used to draw small animated pictures, which are called sprites. It supports the export of sprites as image files (Piskel, n.d.). Its output will be the sprite images of the game.

Clip Studio Paint will be used to draw and edit the characters and other larger pictures. It supports the export of animation as a sequence of images (CELSYS, n.d.). Its output will be the image files that the game screens will show.

### Peopleware

This section identifies the people involved in developing, using, and supporting the proposed system. The following list presents each role.

- **Developer:** The researcher will design, program, test, and build the game. The researcher will also prepare the division items and install the game on the devices.
- **Learners:** Grade 4 learners of Baluan Elementary School are the intended users. They will play the game to practice basic division facts.
- **Grade 4 teacher:** The teacher will check the division items for accuracy and for their fit with the MATATAG Curriculum. The teacher will do this outside the game, which will have no teacher account or dashboard.

### Network

This section explains the proposed connection requirements and data storage of the system. DiviRush will work offline, so learners will not need an internet connection to play.

During development, the developer will need an internet connection to download the tools and to send project files to GitHub. During installation, the APK will be copied to the device and opened there. A connection will be needed only if the file is sent online. During use, the game will not connect to any server.

The game will store its data in one file on the device. Godot provides a private folder for saved files on mobile devices (Godot Engine, n.d.-b). The file will hold the nickname, buddy, settings, trophies, gameplay records, and the best stars, score, and time for each level. Other applications cannot open files in this internal storage, and Android removes them when the application is uninstalled (Android Developers, 2026b). The game will have no cloud copy, so removed data cannot be restored.

## How the Project Will Work

This section describes the proposed flow from opening the system to completing and saving an activity. The flow has five parts: Startup, Main Menu, Selection, Playing a Level, and Completion and Saving. Figures 4 to 8 show one part each. A circle continues the flow in the same part, and a pentagon continues it in another part with the same letter.

### Part 1: Startup

This section explains what will happen when the learner opens the game. Figure 4 shows the flow of this part.

The game will first check its save file. If the file is readable, the game will load the saved data. If the file is missing or not readable, the game will use the starting values. The Start-up Menu will then appear.

If the learner presses the Back button on the Start-up Menu, the game will show an exit message. Choosing Exit will save the data and close the game, while choosing to stay will return to the Start-up Menu. If the learner taps to start, the game will check for a saved nickname. A learner with a saved nickname will go to the Main Menu.

![[chapter-iii-flowchart-img01.png|540]]

*Figure 4. Flowchart Part 1: Startup*

A new learner will go to the Welcome screen. The Back button on this screen will return to the Start-up Menu. The learner will enter a nickname and choose a buddy, which may be Ana, Migo, or both. A valid nickname has 1 to 12 characters and uses only letters, numbers, and spaces. The learner cannot continue until the nickname is valid. The game will then save the profile and show the picture lessons. There will be eight lessons. One of them will show how to solve a missed item, and the last one will let the learner try one item without a timer. After the lessons, the learner will go to the Main Menu.

### Part 2: Main Menu

This section explains the options on the Main Menu. Figure 5 shows the flow of this part.

Play will open Episode Select, which is explained in Part 3. How to Play will show the picture lessons again. Trophies will show the 29 trophies and the gameplay records. Profile will show the learner's profile, where the learner may change the nickname, the buddy, and the trophy on display. Settings will let the learner turn the music, sound effects, vibration, vinculum, and the solution steps on or off. With the vinculum on, which is the starting choice, each item will be shown as long division, the way learners write it in class: the divisor on the left, the dividend under the bar, and the answer on top. With it off, the item will be shown with the ÷ sign. The game will save any change, and these screens will return to the Main Menu.

The Back button will return to the Start-up Menu. Exit will show the exit message. If the learner chooses Exit in the message, the game will save the data and close. If not, the Main Menu will remain open.

![[chapter-iii-flowchart-img02.png|540]]

*Figure 5. Flowchart Part 2: Main Menu*

### Part 3: Selection

This section explains how the learner will choose a level. Figure 6 shows the flow of this part.

![[chapter-iii-flowchart-img03.png|540]]

*Figure 6. Flowchart Part 3: Selection*

The learner will first choose one of five episodes on Episode Select. The first episode, Division Words, will open Words Select, where the learner will choose Words Easy, Words Medium, or Words Hard. Each will start five questions on the words of division, such as quotient, dividend, and divisor, with no timer and no points. Four correct answers out of five will pass it, and the game will save the best number of correct answers.

After a pass, a Next Level button will start the next Words level, and after Words Hard, a Next Episode button will open the second episode. Words Medium will open after Words Easy is passed, and Words Hard after Words Medium. The three Words levels will give no stars, but they will have three trophies of their own: Word Starter, Word Expert, and Perfect Words. A trophy earned in a Words level will be saved at once and shown on a banner at the end of that level. After the third Words level is passed, the game will ask, "Are you ready to solve divisions?" The learner may tap "I'm ready!" to go to the second episode, Easy Facts, or "Not yet" to stay. Easy Facts will open only after all three Words levels are passed.

For the other four episodes, the learner will choose Easy, Medium, or Hard on Difficulty Select, and then one of five levels on Level Select. An open choice will lead to the next screen, and an open level will start the play described in Part 4.

Some choices will be locked at first. If the learner taps a locked choice, the game will show how to open it and stay on the same screen. The Back button will return to the screen before it, so Level Select will return to Difficulty Select, Difficulty Select and Words Select to Episode Select, and Episode Select to the Main Menu.

### Part 4: Playing a Level

This section explains the main activity of the game. Figure 7 shows the flow of this part.

The game will load the 10 items of the level and shuffle them. It will then show one item, the answer bubbles, and the timer. Easy will show three bubbles for 15 seconds, Medium will show four bubbles for 10 seconds, and Hard will show four bubbles for 7 seconds.

Two things may happen next. First, the learner may tap the Pause button, press the Back button of the device, or leave the game, such as by opening another application. The game will then pause and show the Paused card, which has four buttons with icons. Resume will show the same item with the time left, and Restart will begin the level again. Levels will return to Level Select, or to Words Select in a Words level, without saving the unfinished level. Settings will show the settings on the same card, so the learner can change them and go back without leaving the level. The Words levels have the same Pause button. Second, the learner may tap a bubble, or the time may end.

![[chapter-iii-flowchart-img04.png|540]]

*Figure 7. Flowchart Part 4: Playing a Level*

If the time ends before a tap, the game will show "Time's up!" and the correct answer, and the item will count as wrong. If the learner taps a wrong answer, the bubble will turn red, and the game will show the correct answer in green.

After a wrong answer or a time-out, the game will show how to solve the item, the way learners solve it in their notebooks. For 56 ÷ 8, it will show 8 × 7 = 56 and then 56 − 56 = 0 under the long division sign. When the divisor or the dividend is missing, as in 56 ÷ ☐ = 7, it will show only the multiplication that finds it, 8 × 7 = 56. The learner will tap Next to go on, and the time spent on this step will not count in the level's time. The learner may turn this step off in Settings.

If the learner taps the correct answer, the bubble will turn green, and the game will add points. A correct answer will give 10 points and one point for each full second left. It will give five more points from the fourth correct answer in a row. A wrong answer will not reduce the score. The next item will follow until all 10 items are done.

### Part 5: Completion and Saving

This section explains what will happen after the tenth item. Figure 8 shows the flow of this part.

The game will compute the stars, score, and time of the level. Eight correct answers will earn one star, nine will earn two stars, and ten will earn three stars. If the learner earns at least one star, the game will mark the level as passed and open the next level. Passing the fifth level of Easy will open Medium and the Easy levels of the next episode, and passing the fifth level of Medium will open Hard.

Whether or not the learner passes, the game will save the best results, records, and new trophies. The Level End screen will then show the result, and a banner will announce any trophy earned in this play. Next Level will start the following level and will appear only if the learner passed and the level is not the fifth. Play again will start the same level. Levels or the Back button will return to Level Select.

![[chapter-iii-flowchart-img05.png|540]]

*Figure 8. Flowchart Part 5: Completion and Saving*
