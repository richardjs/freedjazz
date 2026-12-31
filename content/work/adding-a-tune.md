---
title: Adding a Tune
---

# Adding a Tune

Here is the process for adding a tune to the collection.

#### 1. Select a tune in the U.S. public domain

The most common reason that a tune is in the U.S. public domain is that it was
published 95 years ago. JazzStandards.com has a [list of tunes by
date](https://www.jazzstandards.com/compositions/index-00.htm) that is very
useful for finding tunes in this date range. Wikipedia also has lists of [1920s
jazz standards](https://en.wikipedia.org/wiki/List_of_1920s_jazz_standards) and
[1930s jazz
standards](https://en.wikipedia.org/wiki/List_of_1930s_jazz_standards).

There are other reasons for a tune to be in the public domain, but they are much
less common. See the [IMSLP page on public
domain](https://imslp.org/wiki/Public_domain) for details.

Optionally, you can [create a GitHub
issue](https://github.com/richardjs/freed-jazz/issues/new) to let others know
you're working on the tune and coordinate effort.

#### 2. Find the tune on IMSLP

We don't add a tune to the collection without it first being cataloged and
recognized as U.S. public domain on IMSLP.

Often the tune is already there. Search for the tune's name and the composer's
page. If the tune is part of a larger work, also look for that work. For
example, [My Heart Stood Still](/tunes/my-heart-stood-still/) is on the IMSLP
page for [A Connecticut
Yankee](https://imslp.org/index.php?title=A_Connecticut_Yankee_%28Rodgers%2C_Richard%29).

If the tune isn't on IMSLP, it will need to be added first. If you'd like to do
this yourself (and benefit the music community beyond Freed Jazz!), get started
at the [IMSLP contributor
portal](https://imslp.org/wiki/IMSLP:Contributor_Portal).

#### 3. Create the lead sheet

The lead sheet is made with [MuseScore Studio](https://musescore.org/), based on
the page scans on IMSLP and chords in [iReal Pro](https://www.irealpro.com/).

See the [manual of style](../manual-of-style/) for details about creating the lead
sheet.

The lead sheet is saved as an uncompressed MuseScore folder in the
[repo](https://github.com/richardjs/freed-jazz), under
[scores/](https://github.com/richardjs/freed-jazz/tree/master/scores).

#### 4. Add metadata to the site

In the repo, every tune has a directory under
[content/tunes/](https://github.com/richardjs/freed-jazz/tree/master/content/tunes).
In this directory is an `index.md` file, which contains metadata about the song.
See the file for [My Heart Stood
Still](https://github.com/richardjs/freed-jazz/blob/master/content/tunes/my-heart-stood-still/index.md?plain=1)
for an example.

Create a directory for the tune and add an `index.md` file with appropriate
metadata.

Once a tune has metadata and a score, the tune is part of the collection and
will be included when the repo builds your version of the site. To get it added
to freedjazz.org, open a pull request or [contact us](/contact).
