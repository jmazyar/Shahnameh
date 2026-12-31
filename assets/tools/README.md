# Tools

The app in `web/` needs no build step. These tools made its paintings, its films, their voices and its poem files, and make them again after a change.

## Paintings

```sh
python3 paintings/paint.py               # all pictures, about 15 minutes
python3 paintings/paint.py yemen shirin  # only these stories
python3 paintings/sheet.py yemen shirin  # puts them side by side in paintings/out/sheet.png, to look at them
```

Needs Python 3 with Pillow 11.3 or newer, and in `assets/`: `npm ci && npx playwright install chromium`.

- `lib.py`: people, horses, animals, trees, rocks, tiles, borders.
- `scenes.py`: the opening picture, the ornament between sections, and the first paintings.
- `more.py`: one painting for each of the other stories.
- `episodes.py`: the same for the episodes between the great stories.
- `tales.py`: the later stories, in a richer style. `pages.py`: older stories, painted again in that style.
- `icons.py`: the icon.
- `gilded.py`: the look of all these pages: tinted paper with flowers, birds and animals in gold, blue corners, a verse in a corner, finer people, animals, rocks and trees, all with soft shade. `look()` and `manlook()` give the women and the men different faces, hair and clothes. What `over()` marks runs out over the frame. The films keep the plainer figures of `lib.py`.
- `panels.json`: the corner in which each painting has its verse, `tl` or `tr`. The verse is the first one in `text/src/wisdom.txt` under the story.

Every one of these pictures is drawn by code, and the same code always gives the same picture. Only the months and seasons of the calendar (`web/img/months/`) were painted with AI; `months.py` scales them for the app.

`share.py` makes a small JPEG of each painting (`web/img/share/`), which messengers show with a link. Run it after a painting has changed.

`fonts.py FONT`, in this folder, makes the Nastaliq font small again, if new texts need letters that it lacks.

## Films

```sh
python3 films/make.py         # all films, about an hour
python3 films/make.py zal     # only this one
```

Needs the same as the paintings and uses their figures. [films/README.md](films/README.md) explains how a film is written.

## Voices

```sh
python3 voice/speak.py fa     # records in Persian the films that have no voice yet or whose words have changed
python3 voice/tell.py fa      # the same for the full stories, for listening
```

[voice/README.md](voice/README.md) says what it needs and which voices it uses.

## Pages for search engines

```sh
node pages.mjs FOLDER         # writes the pages and sitemap.xml into this folder
```

The app shows everything in one page, after the `#` of its address, which search engines leave out. `pages.mjs` makes a page of its own for every story in both languages, with the app's own code, and the sitemap that lists them. The Publish workflow runs it, so the pages are only on the website, not in the project.

## Text

```sh
python3 text/align.py && python3 text/export.py   # writes web/data, about 10 seconds
```

`align.py` needs Python 3 with NumPy. Correct mistakes in the files in `text/src`, not in `web/data`:

| File | Holds |
| --- | --- |
| `persian.json` | The Persian text: sections with their couplets and their page in the printed book. A `1` after a couplet marks verses from Mohl's edition |
| `english.json` | The translation by Arthur and Edmond Warner: sections with their lines |
| `titles_en.txt` | The English title of each Persian section, one on each line |
| `stories.txt` | The stories: id, first and last section, titles and one-sentence summaries, in English and Persian |
| `wisdom.txt` | The couplets of advice under the stories: `## id`, the section, the couplets as they stand in the poem, their meaning in both languages, and `by:` when a person of the story speaks |
| `stories/XX.txt` | The simple stories in one language, for reading: `## id`, then one paragraph on each line |
| `tales/XX.txt` | The same stories told shortly, as the words of the films |
| `paintings.txt` | For each story: the page colour, and what the painting shows (read by screen readers) |
| `miniatures.txt` | The old paintings in `web/miniatures`: the number in the museum's page address, width, height, place and years, and what is seen, in English and Persian |
| `glossary.txt` | Meanings of small words, old spellings and names that the dictionary lacks |
| `entries.txt` | Which dictionary entries fit the poem, where a word has several |
| `names.txt`, `words.txt` | Names and words that mean the same in both languages, used to match them |

`align.py` matches the translation to the couplets by the names and words they share, so an English passage can stand a few couplets too early or too late. The openings of some stories are set by hand in `export.py` (`PIN`).

`persian.json` was read from a PDF edition and corrected against [Ganjoor](https://ganjoor.net/ferdousi/shahname). `english.json` was cleaned from scans of the printed volumes, without footnotes. About 1,800 lines the scans had lost and 1,100 misread ones were then taken from the [Perseus text](https://github.com/gregorycrane/Shahnameh) of the same translation. Passages that the PDF edition does not have were added from Jules Mohl's edition on [Persian Wikisource](https://fa.wikisource.org/wiki/شاهنامه_(تصحیح_ژول_مل)), volumes 1 and 2. The other volumes there are scans without text.

The words of the poem, `web/data/dictionary.json`, and the complete dictionary for the search page, `web/data/moein.json`, are made after the text by `python3 text/dictionary.py FILE`, where `FILE` is `MoeinDictionaryProcessed.jsonl` from [this data set](https://huggingface.co/datasets/Maani/MoeinPersi-Fa). With `--missing` it lists the words of the poem that have no entry.

`python3 text/miniature.py find WORDS` looks for old paintings in the open collection of the Metropolitan Museum, and `add ID NUMBER` saves one for a story.
