# Class Timetable

**A weekly class timetable in the sidebar, on desktop and mobile.** And a way
into the notes behind each class.

Class times are stored in your notes' own frontmatter, not in plugin settings. Rename a folder, move a note, or edit the YAML by hand: the timetable follows. Nothing lives in a place Obsidian can't see.

<p>
  <img src="docs/today.png" width="300" alt="The Today tab: a widget with the next class and the time until it starts, the day's classes with free periods between them, and memos at the bottom">
  <img src="docs/sidebar.png" width="300" alt="The Week tab: the class in progress highlighted, exam and assignment chips under their days, and the next exam above the grid">
</p>

### [▶ Try it in your browser, no install](https://elliott-json-park.github.io/obsidian-class-timetable/)

The real plugin, on a made-up timetable. Drag a class to move it, click one to
open its shelves, switch the language. It runs the same `main.js` the release
ships, not a mock-up of it. Nothing is uploaded and no network request is made.

Or install **Class Timetable** from Settings → Community plugins.

## What's new in 3.0

3.0 is a smaller plugin. It does fewer things, and does them with less in the way.

- **Today opens with a widget.** The class in progress, with a ring that fills as it goes and the time left, or the next class and how long until it starts (tomorrow's, once today is over). Click it for *Today's note* and *Open shelves*.
- **Click a class, get today's note.** In the Today tab a class row opens that day's note, or creates it. A new note gets `course:` and `date:` in its frontmatter (only `course:` if your template has frontmatter of its own); its name still comes from your template.
- **Memos.** A small pad at the bottom of Today for things that don't deserve a note: a title and a Markdown body, folded into one line until you open it. A memo written during a class is tagged with that class and the time. *Resolve* sends it to the trash, where you can restore it or delete it for good. Memos live in the plugin's `data.json`, not in your vault.
- **An Exams tab instead of To-do** (called **Coursework** since 3.2). Every exam and assignment, grouped by class. Add one at the top (class, date, exam or assignment, title, and a time for exams), drag the handle to reorder, tick it when it's done. They show up as chips on the Week and Today tabs by themselves. Done items stay with a ✓ and drop off the list 7 days after their date.
- **The Week tab says what matters.** Only the class in progress is highlighted; past classes are no longer greyed out. Free periods show their length, and the next exam within 7 days sits above the grid.
- **One exam panel per class.** A class's shelves list its exams and assignments next to its recent notes.
- **The gear opens the plugin's settings.** Display options (language, hours, upcoming exams) moved there.
- **Removed:** to-dos (the To-do tab, `todo:`, the `- [ ]` collector and `view: todo`), the dots for classes held and `checked:`, the countdown line at the top, and the separate preferences window. If one of these mattered to you, [say why](https://github.com/elliott-json-park/obsidian-class-timetable/issues/new?template=feature_request.yml) and it will be considered.

Nothing is migrated or deleted. Old `todo:` and `checked:` lines stay in your notes as they were; the plugin just doesn't read them any more.

## What it does

**A timetable in the sidebar.** Real clock times on the vertical axis, not period numbers. Overlapping classes split the column instead of hiding each other. The current time is marked, and the class in progress is highlighted.

**Three tabs: Today, Week and Coursework.** Today reads your day from top to bottom: the widget, then the classes in order with free periods between them, then your memos. Use the arrows to look at another day.

**Click a class, get its shelves.** Obsidian can't "open a folder", so the plugin opens a view of one: the folders belonging to that class, laid out like a bookshelf. Square cards are folders, wide cards are files. Beside them are the class's exams and assignments and its recent notes. Create, rename and delete folders and notes right there; names are typed in place, on the card itself.

![The shelf view for one course: its folders and notes, and beside them its exams and assignments and recent notes](docs/shelf.png)

**Start today's note in one step.** Click the class in the Today tab, press *Today's note* in the widget or on its shelves, right-click a class, or bind a hotkey to *Create today's note for the current class*. The file name and body come from a template you define (`{{course}}`, `{{short}}`, `{{date:MMDD}}`, `{{dow}}`, `{{week}}` …). If today's note already exists, it opens instead of being overwritten, even one made by another tool: a note in the class's notes folder with the day's date in its name counts. Each class can use its own template: *Edit class* → *Note template*. The body can also come from a note in your vault (*Edit templates* → *Use a note…*), so a Templater template you already keep works as is. `{{short}}` is the class's *Short name*, or the automatic abbreviation if you left it empty. A template with its own frontmatter decides its own properties: only `course:` is added, so write `date: {{date}}` there if you want the date.

**Every week is not the same week.** The arrows above the grid step through weeks; the label shows the dates and, once you set a semester start, the week number. Right-click a class to mark that one day as **cancelled**: it stays in place, struck through, and stops counting as your next class. A class that only meets every other week takes `odd` or `even`. Set a **semester start** and **end** and the classes are only drawn between them. List **days without classes** (holidays, exam weeks, reading weeks) and every class on those days is struck through at once.

**Day 1–5 instead of weekdays.** If your school runs on a rotating cycle, set *Timetable repeats* in the settings to 2–10 days and give the date of Day 1. The Week tab shows each date's day number and its classes, and holidays push the rest of the cycle back. [More below](#rotating-day-schedules).

**Classes with no set time.** An online class may never meet at a fixed hour. In the class editor, press × on its last time and save: it leaves the grid and sits in a row below it. In frontmatter this is `schedule: []`.

**Plans, without files.** Some things don't deserve a note: a shift, a study group, a dentist appointment. Add them straight onto the grid. A one-time plan carries the date it disappears on, and removes itself once that time has passed.

**Share your week as an image.** *Save as PNG* or *Copy image* from the view's ⋯ menu or the command palette. The whole week is drawn at full size in your current theme, ready to send to a group chat. Saved images go to your attachments folder.

**Four languages.** English, 한국어, 中文, 日本語, picked from Obsidian's own language on first run and switchable in settings without a restart. What gets written to your files never changes with the language: weekdays are always stored as `월 화 수 목 금 토 일`.

## How a class is defined

Any note with a `schedule:` field becomes a class. That's the whole contract.

```yaml
---
schedule:
  - 월 10:30-12:00 @ Room 301
  - 수 10:30-12:00 @ Room 301
---
```

Everything else is optional:

| Key | What it does |
|---|---|
| `title` | Name shown on the block (defaults to the file or folder name) |
| `subtitle` | Small line under the name. Line breaks are kept |
| `notes` | Folder new notes are created in. Follows the folder if you move it |
| `shortcuts` | Files pinned to the top of the right-click menu |
| `color` | Block color. Omit it and one is picked from the palette |
| `semester` | Filter, so last term's classes can stay in the vault |
| `exam` | Exams, one per line: `2026-10-22 13:00-15:00 Midterm`. End the line with `[[a note]]` to link one |
| `due` | Assignments, one per line: `2026-10-15 Problem set 1`. A `✓` at the end marks it done |
| `cancelled` | Dates this class does not meet: `2026-10-05` |
| `short` | Short name used when the column is too narrow for the full one |
| `template` | Note template for this class's today's note (its name from Settings → Note templates). Omit it for the default |
| `from`, `until` | Dates this class runs, for a class that only meets part of the semester: `2026-09-01` |

Times are read generously: `월`, `월요일`, `mon`, `m`, `月`, `一` all work, as do `9`, `9:00`, `09:00` and `0900`.

## Exams and assignments

```yaml
---
schedule:
  - mon 10:30-12:00 @ Room 301
  - wed 10:30-12:00 odd @ Lab 2     # odd weeks only; `even` for the others
  - 2027-01-08 09:00-17:00 @ Hall C  # a date instead of a day: that day only
exam:
  - 2026-10-22 13:00-15:00 Midterm [[Statistics Midterm]]  # the linked note is optional
due:
  - 2026-10-08 Reading response ✓  # done
  - 2026-10-15 Problem set 1
cancelled:
  - 2026-10-05
---
```

You rarely type any of this. Add exams and assignments in the **Coursework** tab or on a class's shelves, and they are written to that class note's `exam:` and `due:`.

- **Exam or assignment.** An exam can have a time (`13:00` or `13:00-15:00`); an assignment is a date and a title.
- **Link a note.** Create one or pick an existing one when you add or edit an item, or write `[[the note]]` at the end of the line yourself (a QuickAdd macro can do it too). Clicking the item then opens that note, and renaming the note updates the line. A new note goes where the class's lecture notes go.
- **Click one to edit it** (if it has a note, *Edit* is in the right-click menu), right-click for *Mark as done* and *Delete*. Done adds a `✓` to the end of the line, so the record stays.
- **Missed assignments stay.** An unfinished one that has passed stays in red (*2d late*) until you tick it.
- **Done items step back.** They stay struck through with a ✓, and leave the list 7 days after their date.
- **The order is yours.** Drag the handle in the Coursework tab to reorder a class's items. The order is kept in the plugin's settings, not in your notes.
- **Odd and even weeks** are counted from the *Semester start* in Settings; that week is week 1. The edit window tells you which kind this week is.

## Rotating day schedules

By default a class repeats by weekday. For a school that runs Day 1, Day 2 … whatever the weekday, choose *Rotating Day 1–5* (2 to 10 days) under Settings → *Timetable repeats* and set the *Date of Day 1*. Classes then go on a day number:

```yaml
---
schedule:
  - day1 09:00-10:00 @ Room 301
  - day3 13:00-14:00 @ Lab 2
---
```

- **The number moves on by itself**, one per school day. Weekends and *Days without classes* are skipped, so a holiday pushes everything after it back by a day.
- **Snow day, or a number that is off?** Click the day at the top of the Week tab. Mark it as a day without classes, or pick its number, and the following days continue from there. A Saturday you give a number becomes a school day.
- **Weekday classes still work** next to rotating ones, for a club that is always on Wednesday.
- **Pasting** works too: `Biology Day 1,3 9:00-10:00 Room 301`.
- **Calendar export** writes one event per class day, because calendars cannot repeat by day number. Export again after the cycle changes.

The rotation belongs to the semester. A new semester keeps its length and starts counting from the new start date. Separate bell times for shortened days are not supported. For a one-off change, cancel the class on that day and add a time with *On one date*.

## Memos

The bottom of the Today tab is a memo pad. Press *New memo*, type a title and a body (Markdown, `Ctrl`+`Enter` to save). Each memo is one line until you open it. A memo written while a class is in progress is tagged with that class and the time, like *Statistics 10:20*.

*Resolve* moves a memo to the trash below. From there, restore it or delete it for good; *Empty* clears the trash after asking. Memos are kept in the plugin's `data.json` and never become files in your vault.

## Bring in a timetable you already have

*Plus → Add your whole timetable*, or the empty timetable's first button. Paste one class per line; the parser is forgiving:

```
Statistics Mon,Wed 10:30-12:00 Room 301
Linear Algebra Tue 9:00-10:15 @ Hall B
Psychology | Thu 13:00-15:00 | Room 101
통계학 월수 10:30-12:00 301호
```

Days can be `Mon/Wed`, `Mon,Wed`, `MWF`, `TTh`, `MoWeFr`, `월수` or `月水`; times `9-10:30`, `0900-1030` or `1:30-2:45pm`; columns separated by spaces, tabs (a spreadsheet copy) or `|`. You see every class before anything is created, and lines that could not be read are shown in red. A class with the same name as an existing one only gets the new times.

The `.ics` tab reads weekly repeating events from a calendar export; every-other-week events become odd or even weeks. Nothing is fetched; you pick a file.

For irregular or block schedules, use **One-time .ics** instead. Choose a class
that already exists, then select a calendar file containing only that class's
sessions. Review each dated row, the exact destination note, and any excluded
events before you add the sessions. The event summary is shown for review but
does not rename the class. The date, start/end time and location become dated
`schedule:` rows. Existing rows and other properties are preserved; equivalent
date/time/location rows are skipped on reimport. This is an append, not a
calendar synchronizer: changed times or locations are not automatically
replacements and should be reviewed in the existing class.

This opt-in importer accepts complete UTF-8 iCalendar 2.0 files (VERSION and PRODID required) up to 2 MiB and 200
VEVENTs, explicit same-local-day DTSTART/DTEND with minute precision, floating
wall times (the class timetable stores wall-clock slots rather than instants)
and UTC times (converted to the current device's time zone). It
excludes named TZID time zones, all-day events, midnight/overnight spans,
non-zero seconds, UTC events near local clock transitions, DURATION-only
events, parameterized SUMMARY/LOCATION and invalid TEXT escapes, recurrence rules/dates/exceptions and repeated UIDs, cancelled or
tentative events, invalid or ambiguous timestamps, and non-PUBLISH calendar
methods. Exclusions are listed in the preview. No existing class is chosen
automatically and no new class or notes are created. The weekly .ics importer
and its existing time semantics are unchanged.

## Export to a calendar

Settings → *Export to calendar (.ics)*, or the command. The file goes to your attachments folder: the semester's classes as weekly events from the semester start to its end (16 weeks if no end is set), with cancelled days and days without classes left out, plus every exam and unfinished assignment with a reminder the day before. Import it in Google Calendar, Apple Calendar or Outlook.

## Semesters

Settings → *Semester* keeps each semester's name, start, end and days without classes. *Start a new semester…* writes the current semester's name into `semester:` on its classes (nothing else changes, no note moves), then switches to the new one with an empty timetable. Pick a past semester from the list to look at it again.

A class that only runs for half the semester stays in the same semester: give it its own dates under *Edit class* → *Runs* (`from:` and `until:`).

## Days without classes

Settings → *Days without classes*, one per line, a date or a range, with an optional name:

```
2026-11-26 Thanksgiving
2026-10-19 ~ 2026-10-23 Reading week
```

Every class on those days is drawn struck through, the name sits above the day, and *next class* and *today's note* skip them. Nothing is written to your class notes. To cancel just one class on one day, right-click it instead.

## The timetable inside a note

````markdown
```class-timetable
```
````

An empty block draws this week. It is the same timetable as the sidebar, read-only. Options go inside the block, one per line:

| Option | |
|---|---|
| `view: week` | The week (default). `today` for the day's agenda, `upcoming` for the exams and assignments ahead, `assignments` for every exam and assignment of the semester with how many are done |
| `course: Statistics` | With `upcoming` or `assignments`, only that class. Handy inside a class note |
| `height: 420` | Height of the block in pixels |
| `days: 30` | With `view: upcoming`, how far ahead to look |
| `upcoming: false` | Leave the next exam out of the week view |

*Insert timetable into note* and *Insert upcoming exams and deadlines into note* in the command palette write the block for you.

## Getting started

The timetable opens in the right sidebar the first time the plugin is enabled. After that, it's on the ribbon (calendar icon) and in the command palette.

**Just looking?** Press *Try a sample timetable* on the empty timetable (or run *Create a sample timetable*). Five made-up classes appear in a `Timetable sample` folder. *Remove the sample timetable* sends that one folder to the trash when you're done.

**Your own week:**

1. Press *Paste your timetable* and paste the rows you already have, or *Add a class*, or click the **pencil** to unlock editing and drag on an empty cell. Editing is locked by default so a stray click can't move your week.
2. Pick the note or folder the class belongs to. The times are written into that note's frontmatter.
3. Click a class block to open its shelves; right-click for today's note, shortcuts and settings.

The **gear** opens the plugin's settings: course folders, the semester, note templates, language, the hours the grid shows, and the class reminder. The timetable follows Obsidian's light or dark theme.

## Commands

| Command | |
|---|---|
| Timetable | Open the timetable in the sidebar |
| Show today, Show exams and assignments | Open the timetable on that tab |
| Add your whole timetable | Paste rows or pick an `.ics` file |
| Export timetable as a calendar file | The semester's classes, exams and assignments as `.ics` |
| Start a new semester | Keep this term's classes, start the next one empty |
| Undo the last change | Moving a class, cancelling a day, deleting a plan |
| Create today's note for the current class | The class in progress, or the nearest one today, gets today's note from your template |
| Open shelves of the current class | Same class, its shelves |
| Add class, Add plan | Open the editor directly |
| Next week, Previous week, This week | Step the timetable through weeks |
| Insert timetable into note, Insert upcoming exams and deadlines into note, Insert all exams and deadlines of the semester | Write the code block at the cursor |
| Save timetable as PNG, Copy timetable image | The whole week as an image, in your current theme |
| Create a sample timetable, Remove the sample timetable | Look around first, clean up in one step |

## Editing

| | |
|---|---|
| Left click | Open the class's shelves (`Ctrl`/`Cmd` for a new tab). In the Today tab, open that day's note |
| Right click | Menu: today's note, shelves, cancelling that day, shortcuts, then editing the class |
| Pencil → drag | Move a class, or drag its edge to resize. 15-minute steps |
| Plus → *Draw a plan on the grid* → drag | Add a plan on the grid, with no file behind it |

Finer times than 15 minutes are typed in by hand, on purpose: a shaky drag should not produce a class that starts at 11:47.

When a change would overlap another class or plan, a confirmation appears **before** anything is written, listing everything it collides with. An odd-week class and an even-week class at the same hour do not collide.

Mouse, touch and pen are all handled, so editing works the same on a tablet.

## Install

**From the community plugin browser:** Settings → Community plugins → Browse →
"Class Timetable" → Install.

**Manually:** download `main.js`, `manifest.json` and `styles.css` from the
[latest release](https://github.com/elliott-json-park/obsidian-class-timetable/releases/latest),
put them in `<your vault>/.obsidian/plugins/class-timetable/`, then reload
Obsidian and enable **Class Timetable** in *Settings → Community plugins*.

Desktop and mobile both.

## Notes on data

Classes live in your notes, and so do their exams, assignments and cancelled days. Plans, memos, the order of exams, saved semesters and days without classes live in the plugin's `data.json`, since they have no file of their own. That also means they don't sync between devices the way your notes do.

The plugin only writes frontmatter. It never edits the body of a note.

Nothing is ever deleted without asking. *Remove from timetable* clears only the `schedule:` field; the note and its folder stay.

The plugin makes no network requests and collects nothing. It only writes to the clipboard when you press *Copy image*, and never reads from it.

## Feedback

Something broken, or something your semester needs that is not here? [Report a bug](https://github.com/elliott-json-park/obsidian-class-timetable/issues/new?template=bug_report.yml) or [suggest a feature](https://github.com/elliott-json-park/obsidian-class-timetable/issues/new?template=feature_request.yml). The same two links are at the bottom of the plugin's settings. Questions and setups go in [Discussions](https://github.com/elliott-json-park/obsidian-class-timetable/discussions). 한국어로 적으셔도 됩니다.

## Message after an update

After you update Class Timetable, the first time you open the timetable yourself, a small window asks for a GitHub star or a [coffee](https://buymeacoffee.com/elliottpark) if you find the plugin useful. It appears once per new version, only for people who updated (never on a fresh install) and never at start-up. Close it with the ✕ or Esc. Once you press the star button, the window no longer asks for a star. Its buttons open a page in your browser only when you press them, and nothing in the plugin depends on it. There are no other messages or ads.

## Support

Class Timetable is free, and every feature works without paying. If it helps you, you can [buy me a coffee](https://buymeacoffee.com/elliottpark). The same link is a button at the very bottom of the plugin's settings. It opens the page in your browser only when you press it, and nothing in the plugin changes if you do.

## More from the same author

- **[Vault Orrery](https://community.obsidian.md/plugins/vault-orrery)**: your vault as a 3D galaxy, where every folder is a solar system. Replay how it grew, note by note.
- **[Vault Pet](https://community.obsidian.md/plugins/vault-pet)**: a pixel cat that lives at the bottom of your workspace and levels up as you write.
- **[Tag Graph](https://community.obsidian.md/plugins/tag-graph)**: a graph view for Bases where tags, folders and properties become hubs. Tag, retag and merge by dragging.
- **[Download Pulse](https://community.obsidian.md/plugins/plugin-pulse)**: download stats for plugin authors: every plugin's downloads, rank and milestones in one dashboard.

## 한국어

수업 시간표를 옵시디언 사이드바에 띄워 두고, 블록을 누르면 그 수업의 폴더들이 책장처럼 펼쳐집니다. 시간 정보는 플러그인 설정이 아니라 **노트의 frontmatter**에 저장되므로 폴더를 옮기거나 이름을 바꿔도 깨지지 않습니다.

`schedule:` 한 줄만 있으면 어떤 노트든 수업이 됩니다.

```yaml
---
schedule:
  - 월 10:30-12:00 @ 301호
  - 수 10:30-12:00 odd @ 301호
exam:
  - 2026-10-22 13:00 중간고사
due:
  - 2026-10-15 과제 1
cancelled:
  - 2026-10-05
---
```

**3.0에서 바뀐 것**

- **오늘 탭 맨 위의 위젯.** 지금 듣는 수업(진행 링과 남은 시간)이나 다음 수업(오늘이 끝났으면 내일 수업)이 보입니다. 누르면 **오늘 노트**와 **책장 열기** 버튼이 나옵니다.
- **수업을 누르면 그날 노트.** 오늘 탭에서 수업 줄을 누르면 그날 노트를 열거나 새로 만듭니다. 새 노트의 frontmatter에는 `course:`와 `date:`가 들어가고(템플릿에 자체 frontmatter가 있으면 `course:`만), 이름은 지금처럼 템플릿을 따릅니다. 템플릿의 `{{short}}`는 수업의 짧은 이름(비웠으면 자동 약칭)으로 바뀝니다.
- **메모.** 노트까지는 필요 없는 것을 오늘 탭 아래에 적어 둡니다. 제목과 본문(마크다운)을 쓰고, 평소엔 한 줄로 접혀 있습니다. 수업 중에 쓴 메모에는 "통계학 14:20"처럼 수업과 시각이 붙습니다. **해결**을 누르면 휴지통으로 가고, 거기서 되살리거나 영구 삭제합니다. 메모는 볼트가 아니라 플러그인 설정(`data.json`)에만 저장됩니다.
- **할 일 탭 대신 시험/과제 탭.** 시험과 과제를 수업별로 모아 봅니다. 맨 위 칸에서 수업, 날짜, 시험/과제, 제목(시험은 시각까지)을 정해 추가하고, 손잡이를 끌어 순서를 바꾸고, 끝나면 체크합니다. 주간과 오늘 탭에는 칩으로 저절로 나옵니다. 끝낸 것은 ✓ 표시로 남았다가 날짜에서 7일이 지나면 목록에서 빠집니다.
- **주간 탭.** 지난 수업을 회색으로 칠하지 않고 지금 수업만 강조합니다. 공강 길이가 보이고, 7일 안의 시험은 시간표 위에 뜹니다.
- **책장.** 그 수업의 시험/과제 패널과 최근 노트가 나란히 있습니다.
- **톱니는 플러그인 설정을 엽니다.** 언어, 보이는 시간대 같은 화면 설정도 거기로 옮겼습니다.
- **뺀 것:** 할 일(할 일 탭, `todo:`, 노트 속 `- [ ]` 모으기, `view: todo`), 수업 기록 점과 `checked:`, 맨 위 카운트다운 줄, 따로 있던 환경설정 창. 꼭 필요하셨다면 이유와 함께 [알려 주세요](https://github.com/elliott-json-park/obsidian-class-timetable/issues/new?template=feature_request.yml).

옮기거나 지우는 것은 없습니다. 노트에 있던 `todo:`와 `checked:` 줄은 그대로 남고, 플러그인이 더 읽지 않을 뿐입니다.

**Day 순환 시간표(3.5).** 요일이 아니라 Day 1~5처럼 수업일마다 돌아가는 학교라면 설정의 **시간표 반복**에서 순환(2~10일)을 고르고 Day 1 날짜를 적으세요. 기본값은 요일입니다. 수업은 `day1 09:00-10:00`처럼 적히고, 주말과 수업 없는 날은 건너뛰어 뒤로 밀립니다. 갑자기 쉬거나 번호가 어긋난 날은 주간 탭의 요일 머리를 눌러 고치면 그 뒤가 이어서 바뀝니다.

**시험/과제에 노트 연결(3.2).** 추가하거나 고칠 때 새 노트를 만들거나 있는 노트를 고르면, 시간표에서 눌렀을 때 그 노트가 열립니다. 줄 끝에 `[[노트]]`를 직접 적어도 됩니다. 수업마다 다른 노트 템플릿은 **수업 고치기 → 노트 템플릿**에서 정합니다. 템플릿 본문은 볼트의 노트에서 가져올 수도 있습니다(3.3).

처음 켜면 시간표가 오른쪽 사이드바에 열립니다. 먼저 둘러보고 싶다면 빈 시간표의 **예시 시간표 불러오기**를 누르세요. 다섯 과목짜리 예시가 `시간표 예시` 폴더에 만들어지고, 다 보면 **예시 시간표 지우기** 명령으로 한 번에 치울 수 있습니다.

격자 위의 화살표로 지난주와 다음 주를 넘겨 봅니다. 수업을 우클릭하면 **그 날 하루만 휴강**으로 표시할 수 있고, 격주 수업은 시간 뒤에 `odd`(홀수 주)나 `even`(짝수 주)을 붙입니다. 설정에 **학기 시작일과 종료일**을 적으면 주차가 표시되고 그 사이에만 수업이 보이며, 공휴일이나 시험 주간은 **수업 없는 날**에 한 줄씩 적습니다(`2026-10-09 한글날`).

포털이나 엑셀에 있는 시간표는 **＋ → 시간표 한 번에 등록**에 붙여넣으세요(`통계학 월수 10:30-12:00 301호`). 캘린더의 `.ics` 파일도 읽고, 반대로 학기 시간표와 시험/과제(하루 전 알림)를 `.ics`로 내보낼 수 있습니다.

화면 언어는 처음에 옵시디언 언어를 따라 정해지고, 설정에서 한국어, English, 中文, 日本語 중에 바꿀 수 있습니다. 파일에 저장되는 요일 표기는 언어와 상관없이 항상 `월 화 수 목 금 토 일`입니다.

버그나 필요한 기능은 설정 아래쪽 **의견 보내기**로 알려 주세요. 모든 기능은 무료이고, 도움이 되었다면 설정 맨 아래 단추로 [커피 한 잔을 후원](https://buymeacoffee.com/elliottpark)할 수 있습니다.

## License

MIT
