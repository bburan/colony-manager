---
title: Changelog
section: Changelog
order: 10
summary: What changed in the app, newest first.
see_also: overview, navigation
---

# Changelog

Each entry below is one update to the live app, dated by the day it
landed, newest first. Only changes you would notice while using the
database are listed — a page that moved, a filter that now returns
different rows, a new field, a new kind of data file. Internal work with
no visible effect is left out.

If something on a page does not match what the rest of this help says,
check here first: the behaviour probably changed.

## 2026-12-01

**View-only accounts.** An account can now be marked **View only** — for
example, for a veterinarian who needs to review records. It sees every
page an editor does, but without the buttons to add, edit or delete
anything. New accounts now start out view-only: when approving one, an
administrator should also untick **View only** if that person needs to
make changes. Existing accounts are unaffected. See
[Accounts and user management](/help/users).

**Administrators can set a password.** Someone locked out of their
account no longer needs a database fix: an administrator can set a new
password for them with the key button on the User Management page. See
[Accounts and user management](/help/users).

**Add someone ahead of their first sign-in.** Administrators can add an
account directly with the new person-plus button on User Management. If
the email matches the one the person uses for single sign-on, their
first sign-in goes straight in, with no wait for approval. See
[Accounts and user management](/help/users).

## 2026-11-18

**Delete an uploaded file.** Files of a data type that accepts uploads
now have a red trash button on their row. After you confirm, the file
is removed from the storage along with its record — this cannot be
undone. Instrument data that arrives by sync cannot be deleted this
way. See [Working with data files](/help/data-files).

**See an animal's procedures at a glance.** A new Timeline table at the
top of the animal page lists each run of a procedure — same procedure,
target, side and tags — with its first and last date, how many times it
was done and over how many days. Another procedure in between starts a
new row, so behavior before and after a surgery shows as two runs either
side of it. Only completed events are counted. See
[The animal page](/help/animal-detail).

## 2026-11-17

**Jump straight to an ear.** Typing an animal ID with `L` or `R` on the
end — `B032-1L` — in the navigation bar's search box lists that
animal's left or right ear first, so pressing Enter opens it. The rest
must be the animal's full ID; `G020-1 left` still works too. See
[Finding your way around](/help/navigation).

**The ear page is laid out like the animal page.** The ear, animal and
notes cards now run down the left. Images, unmatched images, files and
events are collapsible sections on the right: images and unmatched
images start open, files and events closed — click a title to open it.
See [The ear page](/help/ear-detail).

**ABR adaptation recordings.** ABR adaptation runs can now be added as a
data type. Their files offer waveform, overlay, train and EEG spectrum
PDFs, plus a *Trials* table (trains averaged and rejected) and a
*Stimulus* table (bursts per train, rate, duration). An administrator
needs to add the data type under Settings → Data Types before these
files are picked up. See [CFTS data](/help/mmm-db-cfts).

**Stimulus checks for MLR/LLR and EFR.** MLR/LLR files have a new
*Stimulus PDF* showing what the monitor microphone recorded. On EFR
files, *Stimulus SPL PDF* is replaced by a *Mic spectrum PDF* and a
*Stimulus level* table comparing the measured level with the requested
one. These buttons only work once the separate stimulus-check
processing step has been run on a recording.

## 2026-10-21

**ABRpresto thresholds on ABR files.** ABR I/O runs have a new
*ABRpresto Thresholds* view showing the thresholds ABRpresto estimated
automatically, next to the existing manually picked *Thresholds*. It
only shows results for runs that ABRpresto has been run on. See
[CFTS data](/help/mmm-db-cfts).

## 2026-10-14

**Filter the dashboard's recently completed events.** The *Recently
Completed Events* panel has an *Event type* dropdown (choosing a parent
procedure includes its subtypes) and a *Last N days* box for how far
back to look, still 7 by default. The panel updates in place without
reloading the page, and *Expand all* opens every animal's row at once.
See [Dashboard](/help/dashboard).

**CFTS sessions tag their events.** When an event is created
automatically from a CFTS recording (ABR, DPOAE, EFR, MEMR and so on)
whose folder name says *pre-histology*, *1d post-exposure* or *2w
post-exposure* (or *2 week post-exposure*), the event now gets the
matching tag. Events created before today are not tagged
retroactively; add the tag by editing the event if you need it. See
[CFTS data](/help/mmm-db-cfts).

## 2026-10-13

**Filter an animal's events.** The Events panel on an animal's page has
two new dropdowns: *Event type* shows only events of one procedure
(choosing a parent procedure includes its subtypes), and *File type*
shows only events with a file of that type, listing just those files.
Use *Clear* to see everything again. See
[Animal detail](/help/animal-detail).

**Write text notes on an animal.** *New Text Note* under an animal's
Files opens an editor for a note saved as a file attached to the animal.
Formatted text pasted from Word or Outlook keeps its headings, bold,
lists and tables. Notes, and any other `.md` or `.txt` file, open with
a read button, and notes written here can be edited later. See
[Animal detail](/help/animal-detail).

**Event side is cleared when it no longer applies.** Editing an event
and switching it to a target with no side (left/right) used to keep the
old side anyway. It is now dropped. Events saved that way still show the
stale side; edit and re-save them to clear it.

## 2026-09-30

**Filter animals by data type.** The Animal Overview has a new *Data
Type* filter that keeps only animals with at least one event carrying a
file of the chosen type, such as *ABR IO (Freefield)*. See the
[Animal list](/help/animal-list) help.

**Data sync no longer stops partway through.** The sync could crash when
a data file matched an animal with a recorded termination date, leaving
every file after it unprocessed. Those files are picked up on the next
sync; nothing needs to be re-entered.

**A tidier dashboard.** On a narrow window or a phone the Weights table
now scrolls sideways inside its panel instead of spilling off the page,
with the Animal column pinned and today's date scrolled into view. The
*Upcoming Litters* and *Animals Without a Study* panels are gone — use
the breeding pair pages and the [animal list](/help/animal-list) with
the Study filter instead. See [Dashboard](/help/dashboard).

**Click ABRs from the freefield rig are recognized.** Run folders ending
in `abr_io_click_freefield` are now picked up by the data sync as *ABR
IO (Click, freefield)*, with the same PDFs, thresholds and analysis
status as other ABRs. Existing runs appear after the next sync. See
[CFTS data](/help/mmm-db-cfts).

**Ages show in weeks by default.** Every age in the app now displays in
weeks until you pick days or months from the clock menu in the
navigation bar, which still applies for the rest of your session. See
[Navigation](/help/navigation).

## 2026-09-25

**The app has its own icon.** Browser tabs, bookmarks and the bookmark
bar now show the blue DNA mark from the top left of the navigation bar
instead of a blank page symbol. A bookmark you saved earlier may keep
showing the blank one until you open the page again or re-add it.

## 2026-09-24

**Every analyzable file shows whether it has been analyzed.** Files whose
analysis the app can check — ABR, IHC/OHC counts, synaptograms — now
carry a small badge at the right of their row: *Analyzed*, *Partial*,
*Not analyzed*, *Unchecked* (not scanned yet) or *Skipped*. It replaces
the old green/orange dot, which looked too much like the review-status
dot beside it. Confocal image rows on the ear page, which showed nothing
before, have it too. Hover the badge for the detail. See [Working with
data files](/help/data-files).

**Mark extra copies so nobody analyzes them.** When there is more than
one image of the same ear and frequency, click a file's analysis badge
and choose **Skip** for the copies that don't need analysis. A skipped
file drops off [Needs Analysis](/help/unrated-data) and out of the
[Analysis Scoreboard](/help/analysis-scoreboard). Skip is different from
**Excluded**: excluded means the file is flawed, skip means it is fine
but not needed. **Analyze** is for keeping more than one copy on
purpose; every file starts as **Not set**, which is analyzed as before.
The menu's *What do these mean?* link explains the three.

**Needs Analysis is shorter.** Files marked Excluded or Missing used to
stay on [Needs Analysis](/help/unrated-data) and count as "not started"
on the scoreboard. They are now left out of both, so the completion
percentages may go up.

**The histology grid's black glow asks for a decision.** A square with
more than one file used to glow black no matter what. It now clears
once the extra copies are set to Skip or Excluded, or every copy is set
to Analyze. Skipped and excluded copies are also ignored for the orange
"marked analyzed but no analysis" glow. See the [histology
grid](/help/histology-grid).

**Poor histology and missing regions are left out of the analysis
counts.** Confocal files whose image is marked *Poor histology* or
*Region missing* no longer appear on [Needs
Analysis](/help/unrated-data) or anywhere on the [Analysis
Scoreboard](/help/analysis-scoreboard) — even if someone analyzed them —
and their badge names the image status instead of *Not analyzed*. The
scoreboard's per-analyst counts and recent activity now also leave out
skipped, excluded and missing files, matching its completion bars, so
some people's totals may drop. Change an image back to *Imaged* and its
files return.

## 2026-09-23

**Image files are easier to read.** Photos, scans and PDFs attached to an
animal or ear used to sit in a grid of small cards, with the filename and
note squeezed into a column a few characters wide. They are now one row
each: a larger thumbnail on the left, and the filename, note and review
status laid out beside it. The note is visible and editable on the row
itself rather than hidden behind a hover — image rows no longer need
expanding at all. Non-image files are unchanged. See [Working with data
files](/help/data-files).

**Uploads take a name and a note, separately.** The upload box used to
have one box per file, and whatever you typed became part of the
filename — so rewording it later left the file named after the old
wording. There are now two boxes: the **name** goes into the filename,
the **note** is kept with the file and can be changed freely. Leave the
name blank and the file is numbered for you — *image 1*, *image 2* —
carrying on past anything already there. An upload never replaces an
existing file: a name already in use gets a number added rather than
overwriting, and that now holds across different file types and
capitalisation too, so you will not end up with two rows you cannot tell
apart.

**PNG photos and PDF dissection notes are recognised.** A photo type
only ever accepted `.jpg` and `.pdf`, and dissection notes only `.jpg`.
Anything else — a `.png` screenshot of a setup or a recording, say —
uploaded and displayed fine but was invisible to the sync, so it would
not have been picked up again if it were ever re-read from the storage.
`.png` and `.jpeg` now count as photos for both, and dissection notes
accept `.pdf` as well. Dropping a `.png` straight into a photo folder
now works too, where the sync used to skip it.

**Animal photos are named in a readable order.** A photo uploaded
through the interface is now filed as *animal - date - name*, where it
used to be *date - animal - note*; a photo covering several animals
separates them with `+` instead of a space. The old order could not be
read back by the sync, so an uploaded photo was invisible to it — a
photo re-scanned from disk would have been missed. Photos uploaded
before today keep their old names until an administrator runs the
one-off rename; nothing you can see in the app changes either way.

**Events cannot be auto-created after an animal died.** The wand button
on an unassigned file, and *Auto-create events* on the
[Unmatched Data Files](/help/unmatched-data) page, now refuse a file
dated after the animal's termination date and say so, instead of
creating the event. A file dated later than the animal's death is
usually attached to the wrong animal — a re-used or mistyped ID — so it
is worth reading the filename before anything else. A file dated *on*
the termination date is fine and still works, since the last procedure
and the euthanasia happen the same day. Scheduled syncs apply the same
rule and leave such files unmatched.

**Moving a file to another event shows fewer options.** The event
dropdown on a file now lists only events on that file's own date rather
than the animal's entire history, which for an old animal was a long
scroll. A file whose date could not be read still shows everything.

## 2026-09-22

**Sign in with your OHSU account.** The sign-in page now has an *OHSU
Login* button above the email and password fields, so you no longer need
a separate Colony Manager password. Your existing password still works —
both routes reach the same account. The first time you use the button,
your OHSU identity is matched to your account by email address; if the
address on your account is not your OHSU one, ask an administrator to
correct it first, or you will be told that no account exists. If OHSU
sign-in is ever unavailable, the password form below it keeps working.

## 2026-09-21

**The navigation bar is more compact.** The "Colony Manager" wordmark and
the separate *Dashboard* item are gone — the DNA mark on the left now
links to the dashboard. *Help* and *Settings* are icon-only: the
question-mark and gear buttons on the right. The species filter and age
unit are unchanged. See [Finding your way around](/help/navigation).

## 2026-09-18

**In-app help.** Every page now has a `?` button in its header that opens
the help for that page, and the whole set is browsable at
[Help](/help/).

**The histology Analysis filter works.** *Pending*, *Needs Review* and
*Done* previously returned no ears at all, so the list and grid looked
empty rather than filtered. All four options now filter properly:
*Pending* is anything still to work on (imaged or needs review), *Done*
is an ear that has images with nothing outstanding, and an ear nobody has
imaged yet is neither. See [The histology list](/help/histology-list).

## 2026-09-17

**Editing a note no longer clears the rest of the animal.** Saving the
notes-only or assign-ID modal on an animal used to un-terminate the
animal, clear its termination date and reason, and drop all of its tags.
Those modals now touch only their own field. If an animal lost its
termination or tags this way, re-enter them from the full edit form.

## 2026-09-16

**A terminated animal's age stops at termination.** Ages used to keep
counting up from the date of birth to today, even after euthanasia. A
terminated animal now shows its age on the day it was terminated, and one
terminated with no date recorded shows `N/A` rather than a made-up
number. Age filters skip those unknown ages instead of matching them by
accident.
