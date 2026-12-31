# The recorded voices

The films are told aloud. A recording is played, made on this computer by a synthetic voice; the film follows it and
waits where the voice needs longer. For a film without a recording, the app uses the voice of the reader's own device,
if there is one.

    python3 speak.py fa              records in Persian what is missing or has changed
    python3 speak.py en zal iraj     records these films in English

It writes `web/voice/LANG/ID.mp3`, about 0.7 MB each, and the times of the captions in `web/voice/LANG.json`.
A film takes about four minutes in English. To be faster, run it in several windows, each with other films;
about one for every two processor cores.
Record a film again when its words in `../text/src/tales` or its times have changed; `npm test` names those that no longer fit.

## The full stories

For listening, `tell.py` reads the long text of each story:

    python3 tell.py en               records in English what is missing or has changed
    python3 tell.py check zal        compares the Persian reading copy of a story with its text

It writes `web/listen/LANG/ID.mp3` and `web/listen/LANG.json`, with the second at which each paragraph begins. Persian is
read from `tell-fa/ID.txt`, the same paragraphs with their vowels. A story that is not there yet is told with the
recording of its film.

## Everything at once

All recordings together take one computer most of a day. The workflow **Record the voices** (Actions tab, started by hand) shares them
between twenty computers with `many.py` and commits the recordings to the branch, in the name of the one who started it.

## What it needs

Node 22, and Python 3 with these packages:

    pip install numpy lameenc sherpa-onnx

The voices are put in `models/` in this folder, or in the folder that the variable `VOICES` names. Download these archives of
[sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models) and unpack them there:

| Language | Archive | Voice | Licence |
| --- | --- | --- | --- |
| English | `kokoro-multi-lang-v1_0` | Michael, number 16 | [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M), Apache 2.0 |
| Persian | `matcha-tts-fa_en-khadijah` | Khadijah | [Matcha](https://huggingface.co/mah92/Khadijah-FA_EN-Matcha-TTS-Model), CC0 |

The Persian voice also needs `vocos-22khz-univ.onnx` from the release [vocoder-models](https://github.com/k2-fsa/sherpa-onnx/releases/tag/vocoder-models), put into its folder.

`VOICES` at the top of `speak.py` says which voice speaks which language. Look at the licence before
choosing another: some voices may not be passed on or not be used by everyone.

## The reading copy for Persian

Persian writing leaves out the short vowels and the linking *-e*, and the voice guesses them wrong. `read-fa.txt` has the captions of
every film once more, with these vowels: `# ID`, then one line for each caption. Only the voice uses it. A few words are spelled for the
ear, such as رو‌دْ (river), which the voice would read *ravad*. When the words of a Persian film change, change them there too.

`captions.mjs` prints what is said when in each film; `speak.py` uses it.
