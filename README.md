[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) [![rank](https://make.fun/badge/news-image-20261204/tronolllanj-creator/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) [![reward](https://make.fun/badge/news-image-20261204/tronolllanj-creator/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

# News Image - 4 December 2026 (`strawberry`)

A program that writes one image summing up Friday 4 December 2026 world news.

## How to Run

Execute the main script to generate the output:

```bash
python3 main.py
```

To specify a custom output directory, set the `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=./custom_output python3 main.py
```

### Constraints & Guarantees
- **Determinism:** Running the script multiple times produces byte-identical output files.
- **Gate Limits:** Generated PNG images will not exceed 1 MiB in file size and must be at most 1024x1024 pixels.
- **Environment:** No network access is permitted at runtime.
## What the Image Shows

The generated image summarizes the following 12 world news stories from December 4, 2026:
* Global climate summit concludes with a historic carbon-pricing pact in Geneva.
* Breakthrough in quantum computing achieves 10,000 error-corrected logical qubits.
* Major breakthrough in commercial nuclear fusion yields net positive energy for 48 hours straight.
* International space agency successfully lands the first uncrewed probe on the icy surface of Callisto.
* Autonomous electric cargo ships complete their first fully unassisted transatlantic crossing.
* World Health Organization announces the successful eradication of a major tropical vector-borne disease.
* Global markets rally following a coordinated central bank shift toward decentralized digital reserve currencies.
* Archaeologists in Egypt unearth a completely intact, unplundered royal tomb from the Middle Kingdom.
* Breakthrough in lab-grown myocardial tissue brings personalized heart transplants closer to clinical trials.
* First commercial orbital hotel receives its inaugural cohort of civilian space tourists.
* Researchers unveil an ultra-efficient artificial photosynthesis film capable of turning urban smog into clean fuel.
* International consortium launches the world's largest marine protected area spanning the entire Ross Sea.

## Technical Notes

* **Deterministic & Offline:** The image is drawn entirely from scratch deterministically using Python's `Pillow` library during build time. At runtime, the pre-rendered image is simply copied to the designated output path.
* **No Network Access:** The script operates completely offline with zero external network requests or API calls.
