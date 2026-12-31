# Working on the app

The app is in [`web/`](../web/): HTML, CSS and JavaScript modules, with no build step. Its only library is [PDF.js](https://mozilla.github.io/pdf.js/), which draws the printed book and is loaded only there. The fonts and the library are included, so nothing is loaded from other sites. A service worker keeps the files for offline use, all but the films, the old paintings, the long recordings and the printed book.

To run it on your computer (needs Node.js 22 or newer), in this folder:

```sh
npm ci
npx playwright install chromium   # only for the tests and the screenshots
npm start                         # serves the app
npm test                          # all tests
npm run screenshots               # takes the two pictures of the README again
npm run live                      # compares the published site with web/ and opens it in each language
```

| Folder | Holds |
| --- | --- |
| [`web/`](../web/) | The app |
| [`web/data/`](../web/data/) | The poem, one file for each chapter, and the simple stories, one file for each language |
| [`web/films/`](../web/films/) | The films: for each story its movements and its cut-out pictures |
| [`web/voice/`](../web/voice/) | The recorded voices of the films, one folder for each language |
| [`web/listen/`](../web/listen/) | The recordings of the full stories, for listening, one folder for each language |
| [`web/miniatures/`](../web/miniatures/) | The old paintings |
| [`web/js/words/`](../web/js/words/) | The words of the app, one file for each language |
| [`assets/tests/`](tests/) | Tests, the script that takes the screenshots, and the one that checks the published site |
| [`assets/tools/`](tools/) | The code that draws the paintings, makes the films, records the voices and puts the two texts side by side |

To put the app online, run the **Publish** workflow from the Actions tab. It runs all tests first and publishes only if they pass. At the end it deletes the earlier deployments from the list on GitHub. Before the first run, set **Settings → Pages → Source** to **GitHub Actions**.
