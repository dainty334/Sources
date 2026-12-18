---
title: "Chapter III – Portable Rules and Creation Guide"
project: DIVIRUSH
type: reference
status: reference
date_saved: 2026-12-08
tags: [divirush, guidelines, chapter-3]
---

> [!info] The researcher's rules for Chapter III
> Saved word for word on 2026-12-08. One change by the researcher on the same day: page numbers stay **centered**, as in the BSIT manuscript and [[D-005 Manuscript Format]].
> In this vault: the draft is [[Chapter III - Draft]], the sources are [[Chapter III - References]], the notes are [[Chapter III - Review Notes]], the figures are in `attachments/` and the Word copies are in `Manuscript/`.

# Chapter III (Technical Background): Rules and Creation Guide

Use this guide to write Chapter III of a BSIT capstone manuscript. Replace every `[bracketed]` item with a confirmed fact about your own project. If a fact is not confirmed, put it in the open-decisions list instead of guessing.

## Where the rules come from

| Source | What it sets |
| --- | --- |
| BSIT manuscript outline | Three sections: technicality of the project (in paragraph form), details of the technologies to be used, and how the project will work. Chapter IV is Methodology. |
| Capstone lecture, Slide 32 | An overview of the current technologies, the proposed technologies, Hardware, Software, Peopleware, and Network, with ideas that connect from section to section. |
| House rules | The "This section" opening, formal and simple English, evidence limits, and the Word format below. |

House rules come from earlier work, not from the outline or the lecture. If your adviser or school gives a different instruction, follow that instruction.

## Required structure

```text
CHAPTER III
TECHNICAL BACKGROUND
(opening paragraph: "This chapter presents ...")

Technicality of the Project
Details of the Technologies to Be Used
    Hardware
    Software
        Development
        Editing Software      (only if the project uses such tools)
    Peopleware
    Network
How the Project Will Work
    (flowchart and explanation; split into numbered parts if it is large)
```

The outline sets the three main sections. Slide 32 sets the four technology topics. The other subsections are a recommended arrangement.

## Writing rules

1. **Open every section and subsection with "This section".** Write a complete sentence that explains the subject, placed directly under the heading and before any list, table, figure, or lower heading. A parent section and its subsections each need one. Only the chapter opening uses "This chapter". Do not add an "Introduction" heading.
2. **Use formal, simple English.** Write complete sentences with one main point per paragraph. Avoid slang, contractions, exaggeration, and repetition. About 10 to 25 words per sentence works well.
3. **Use the right tense.** Use "will" or "proposed" for planned work, present tense for established facts, and past tense for completed surveys or events.
4. **Keep four statuses separate:** proposed, built, tested, and measured benefit. A plan is not a working feature, and a working feature is not proof of improved results.
5. **Do not invent facts.** This covers specifications, versions, licenses, test results, participants, school or client equipment, and system rules.
6. **Agree with Chapter I.** Users, features, scope, and survey statements must match. If you write "as reported in Chapter I", check that Chapter I reports it.
7. **Expand each abbreviation on first use,** such as random access memory (RAM) or Software Development Kit (SDK).
8. **Describe what each tool does in this project.** Leave out brand history, popularity claims, and generic definitions.
9. **Cite official documentation** for tool capabilities, in APA or your required style. It shows what a tool can do, not that you installed or used it. Use the real publication date or "n.d."; a copyright year is not a publication date.
10. **Keep working notes out of the chapter,** such as "to be confirmed" or "not yet implemented". Keep detailed development methods in Chapter IV.

## What to write in each section

### Technicality of the Project

Write this in paragraphs, in this order:

1. The current setting: how the work is done now and which technologies are used, with the source of each claim.
2. The difficulty that the project responds to.
3. The proposed system: its platform, users, main functions, and limits.
4. The main components and what each one handles.

> This section explains the current `[process]` and the proposed technical design of `[project name]`. The proposed system will be a `[type and platform]` for `[intended users]` of `[location]`.

### Details of the Technologies to Be Used

> This section describes the hardware, software, peopleware, and network arrangements for the proposed system. It explains how each part will contribute to development and use.

**Hardware.** Separate the development computer from the user devices. List the processor, memory, graphics, storage, and operating system as bullets. Call user-device requirements "targets" until they are tested on identified devices, and do not promise smooth performance.

> This section presents the development computer and the proposed user-device targets. The following list presents the recorded components.

**Software.** Open the parent section, then give each kept subsection its own opening. For each tool, state its category, task, output, confirmed version, and citation. Put each tool in the correct category: an engine or framework, a language, a code editor, a build tool, or an editing tool. Separate the development operating system from the target platform.

> This section explains the selected software and the role of each tool.

> `[Tool]` will be used to `[task]`. It supports `[capability]` (`[Author, year]`). Its output will be `[output]`.

**Peopleware.** Name the developer, the intended users, and any confirmed support or review roles. Include content validators or evaluators only if the study plan names them. Survey respondents are not automatically the later evaluation participants, and a role does not imply an admin panel.

> This section identifies the people involved in developing, using, and supporting the proposed system.

**Network.** State whether the system works online or offline, where data is stored, what is saved, and what connection is needed for development, installation, and use. Do not add accounts, servers, or cloud storage merely to fill the section.

> This section explains the proposed connection requirements and data storage of the system.

### How the Project Will Work

> This section describes the proposed flow from opening the system to completing and saving an activity.

1. Refer to the flowchart before showing it.
2. Explain the same screens, decisions, and routes in the same order and with the same names.
3. Cover startup, the main menu, selection or input, the main process, feedback or output, saving and loading, errors or retries, back routes, and exit. Skip routes the system does not have.
4. If one flowchart is too crowded, split it into numbered parts with one explanation for each, such as Startup, Selection, Main Process, and Completion and Saving.

## Flowchart rules

| Symbol | Use |
| --- | --- |
| Rounded shape | Start or end |
| Rectangle | Process or action |
| Diamond | Decision, with every branch labeled, such as Yes and No |
| Double-sided box | A group of steps explained in the text |
| Circle | Connector within the same part |
| Pentagon | Connector to another part, with a matching receiving pentagon |

- Give every route an end or a return, and every sending connector a receiving one.
- Confirm a system rule before drawing it. When a rule changes, update the flowchart and the text together.
- Keep the figure, caption, and legend on one page, with readable labels and no spelling errors.
- Keep the editable source, such as a `.drawio` file.
- Assign final figure numbers when the full manuscript is assembled.

## Word format

This is the format used in earlier work. The BSIT outline sets only the Table of Contents and the bibliography placement, so confirm the rest with your school.

| Item | Setting |
| --- | --- |
| Paper | Letter, 8.5 x 11 inches |
| Margins | Left 1.5 inches; top, right, and bottom 1 inch |
| Text | Times New Roman, 12 point, black, double-spaced, justified |
| Chapter title | Centered, on two lines |
| Headings | Word styles: Heading 1 for main sections, Heading 2 and 3 for subsections |
| Page number | Footer, right side |
| Table of Contents | Word's Table of Contents feature (required by the BSIT outline) |
| References | In the manuscript BIBLIOGRAPHY, after the Implementation Plan and before the APPENDICES; keep a separate list while drafting |

## How to create it

1. **Collect the facts.** Gather Chapter I, survey or interview results, adviser comments, computer specifications, tool versions, and system rules.
2. **Set up the notes.** In the new vault, create the notes listed below.
3. **List open decisions.** Record every missing fact and ask the person who can answer it.
4. **Draft the flowchart first.** Trace each route from start to end before writing about it.
5. **Write the chapter in Markdown** with the required structure and openings.
6. **Add citations** and save them in the references note.
7. **Build the Word file** as a new dated copy. Never overwrite the original.
8. **Check it** with the checklist below and look at every page.
9. **Record adviser comments** in a table with the comment, the location, and the correction. Repeat steps 4 to 8 after each change.

| Vault note or folder | Purpose |
| --- | --- |
| `AGENTS.md` | Short instructions for the assistant; paste the prompt below |
| `Chapter III - Portable Rules and Creation Guide.md` | This guide |
| `Chapter III - Draft.md` | The clean chapter text only |
| `Chapter III - References.md` | The cited sources |
| `Chapter III - Review Notes.md` | Adviser comments, open decisions, and revision history |
| `Sources/`, `Figures/`, `Drafts/` | Unchanged originals, flowcharts, and dated Word copies |

## Prompt for the other project

```text
Read "Chapter III - Portable Rules and Creation Guide.md" before working on Chapter III.
Read this project's Chapter I, source notes, and actual project files.
List the missing facts and ask me about them. Do not guess.
Write Chapter III in "Chapter III - Draft.md" using the required structure.
Begin every section and subsection with "This section".
Use formal, simple English and proposed wording for work that is not finished.
Keep the flowchart and its explanation the same.
Run the final checklist and report anything that does not pass.
```

## Final checklist

- [ ] The three main sections and the four technology topics are present.
- [ ] Every section and subsection opens with a complete "This section" sentence.
- [ ] The current setting is described and each claim has a source.
- [ ] Development hardware is separate from user-device targets.
- [ ] Each tool has the correct category, a project role, and a citation where needed.
- [ ] Versions and device targets match the actual project settings.
- [ ] Peopleware names only confirmed or clearly proposed roles.
- [ ] Network separates use from development and installation.
- [ ] The flowchart and text agree, and every route ends or returns.
- [ ] Users, features, and survey statements agree with Chapter I.
- [ ] Nothing proposed is described as built, tested, or proven.
- [ ] No brackets, draft notes, or unexplained abbreviations remain.
- [ ] Every in-text citation has a matching reference entry.
- [ ] Word heading styles are used and every page has been checked.
