# How being human works

A manual for a visitor who has woken up in a human body: how to keep it running, how to live among other humans, how to think straight in it, and how to get from the first glass of water to a free life. It has 26 parts and 149 topics. Every topic has its own demo to play with, "What if" questions with hidden answers, a note on what humans usually skip, and most have the source and the date on which it was checked. There are 60 step-by-step procedures, a glossary of about 420 words, an index and a search.

## Open it

- **The whole site in one file:** `how-being-human-works-one-file.html`. Download it and open it in any browser. It works offline.
- **As a normal site:** open `index.html`. It needs the `js` and `fonts` folders and `style.css` next to it.
- **On GitHub Pages:** in this repository choose Settings, Pages, Deploy from a branch, `main`, `/ (root)`. The `.nojekyll` file is already here.

## Where to start

1. **The roadmap**, the last part, shows the whole route in seven stages. Begin with the lowest item that is still open.
2. **Ground truth**, the cold blue part in the middle, is a separate module about 17 ways in which the human mind misleads itself, with four tools against them. You fall into each trap first and read about it afterwards. Other parts link to the biases that bite there.
3. **Emergency** at the top of every page has the Indian helplines and the first steps.
4. **Search** opens with the button or the `/` key.

## Which country, and how fresh

Laws, papers, tax and helplines are for **India**, checked on **29 December 2026**. Boxes called "If you landed in another country" give the principle. Rules that change are marked, with a link to look again. The body, the mind and the biases are the same everywhere.

This is education and not medical, legal or financial advice. Figures in the demos are examples or sketches wherever the page says so.

## Private by design

No accounts, no tracking, no requests to other servers. Ticks, the map of people and the dials are kept in your own browser only.

## What is in the folder

| Path | What it is |
| --- | --- |
| `index.html`, `style.css` | The built page |
| `js/core.js`, `js/kit.js` | Drawing, the heat camera, the human figure, charts and small games |
| `js/bands.js` | The moving heat scene above each part |
| `js/d-00.js` to `js/d-26.js` | The demos, one file for each part |
| `js/main.js` | Search, contents, index, glossary, ticks |
| `js/data.js` | What if questions and glossary, made by the build |
| `parts/*.txt` | The text of each part in a simple format |
| `src/` | Page frame and styles |
| `tools/build.py` | Puts it all together |
| `tools/make_alien_font.py` | Draws the invented alphabet |
| `fonts/` | The typefaces with their licence |

## Change it

Edit a text in `parts/` or a demo in `js/`, then run:

```
python3 tools/build.py
```

It needs Python 3 and nothing else. It rebuilds the page and the one-file version and prints the counts and any broken link inside the site.

Credits are in `CREDITS.md`.
