---
title: The ear page
section: Histology
order: 30
summary: Processing dates, confocal images, and the files attached to one ear.
see_also: histology-list, histology-grid, animal-detail, data-files
---

# The ear page

Everything about one ear of one animal: its processing history, the
confocal images taken from it, and the files those produced.

The page is laid out like the [animal page](/help/animal-detail): summary
cards down the left, and the longer lists in collapsible sections on the
right.

## The cards on the left

**Ear** — cryoprotection, dissection and immunolabel dates, the
immunolabeling panel, and ear tags. The pencil edits all of them.

**Animal** — a read-only summary of the animal. The arrow button in its
header opens the [animal page](/help/animal-detail).

**Notes** — the animal's notes (read-only here) and free text about this
ear. The pencil edits the ear's notes.

## The sections on the right

Click a section's title to open or close it. **Images** and **Unmatched
Images** start open; **Files** and **Events** start closed.

### Images

One row per confocal image, grouped by image type and sorted by frequency,
with:

- the **frequency** in kHz;
- the **status** — Imaged, Analyzed, Needs review, Region missing or Poor
  histology — which is what the [grid](/help/histology-grid) colours;
- the **files** linked to it, with their preview buttons;
- **notes**;
- edit and delete actions.

The **Add Images** button adds images. Creating an image row also
sweeps the ear's unmatched files: any whose parsed frequency and image
type match the new row are linked to it immediately, and the Unmatched
Images section shrinks accordingly.

### Unmatched Images

Appears only when there is something to show: files whose filename names
*this* ear but which did not link to any image row. Almost always the
frequency or the image type in the filename does not correspond to an
image that has been created yet.

Two ways out: create the missing image row with **Add Images** above, which links the file
automatically, or correct the file's name on disk and re-run the sync.

### Files

Data files attached to the ear itself, rather than to one of its images.
Dissection photographs and notes usually live here. The **Upload** button
adds one by hand; see [Working with data files](/help/data-files).

### Events

Shown when the ear has events — that is, animal events recorded against
this side. Grouped by date, same as on the animal page.

> An ear can only be deleted while it has no images — from the
> [histology list](/help/histology-list). Delete the images first if an
> ear was created in error.
