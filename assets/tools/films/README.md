# The films

Each film is one file in `stories/`, named after the story (`-` becomes `_`). It says which pieces are on the
stage and how they move; the drawings are those of `../paintings`. `make.py` draws every piece once, packs them into
sheets and saves them in `web/films` together with the movements, which `web/js/film.js` plays.

    python3 script.py zal       the sentences of the story, with their numbers and seconds
    python3 make.py zal         makes the film (and adds it to web/films/list.json)
    python3 make.py             makes all of them, and the border

It needs the same as `../paintings/paint.py`. A finished film is 1 to 2 MB.
Only what is seen is kept: after a change of the camera or the stage in `web/js/film.js`, make all films again.

## Writing one

The words of a film are the short version of its story (`../text/src/tales`). Every paragraph stays long enough to be read in
the slower of the two languages, and the shots follow its sentences:

```python
from cast import *
from sets import *
from stage import Film


def film():
    f = Film("zal", "#1f3f3a")              # the story, and the colour around the picture
    s = f.shot(0, 0, 2)                     # paragraph 0, sentences 0 and 1
    s.add(sky("day"), far_hills(), meadow())
    hero = s.add(Person(300, 830, "#2b4fa0", hat="turban"))
    hero.walk(0, 2, x=700)                  # from second 0, for 2 seconds
    hero.talk((s.at(1), s.D))               # from the second sentence to the end of the shot
    s.cam((0, 0, 40, 1.1), (s.D, 60, 40, 1.3))   # time, x, y, zoom
    return f
```

- **The stage** is 1600 × 900, a person is about 250 high and stands with the feet at x, y. Sets are wider, so that the view can move.
- **Order**: what is added later is in front. `depth` below 1 moves less with the view, like something far away.
- **Shots** must follow each other without a gap; `f.shot` says so if they do not. Halves are allowed: `1.5` is the middle of the second sentence.
- **`to(t, seconds, how, x=…, y=…, r=…, s=…, o=…)`** moves anything; `swing` lets it sway. A new movement takes over from one that is still under way.
- **Hands**: `person.front.hold(t, x, y)` brings a hand to a place measured from the feet, x forward. `person.front.hand.add(blade())` puts something in it.
- **Seated** figures sit at the `y` of their `seat` minus 38 × its size.

| File | What is in it |
|---|---|
| `stage.py` | pieces, movements, shots, and saving them |
| `puppets.py` | people, horses, the Simurgh, dragons, divs, fire, snow |
| `sets.py` | skies, mountains, gardens, palaces, caves |
| `cast.py` | Rostam, Rakhsh and others who come back in several films |
| `pack.mjs` | draws the pieces with Chromium and packs them into sheets |
| `seen.mjs` | finds which part of a piece is ever on the stage; the rest is left out |
