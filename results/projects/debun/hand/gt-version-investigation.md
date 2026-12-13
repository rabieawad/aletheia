# Versions for ground-truth evidence rows that had none (ground-truth/ground-truth-evidence.csv, use_version=False)

Method: the evidence file itself (input/bundles/<site>/<file>), searched for version markers that belong to the
library (banner, VERSION / version field, core-js shared store, React renderer version, three REVISION), then for
release-specific strings (string literals that appear or disappear in a given release). Not Aletheia's index matching.
Nothing in ground-truth/ was changed.

## Exact version found (marker in the code)

| site | library | version | evidence in the file |
|---|---|---|---|
| amazon.com | core-js | 3.17.3 | `versions.push({version:"3.17.3",mode:...})` |
| apnews.com | core-js | 3.36.1 | core-js shared store, version "3.36.1" |
| apnews.com | lodash | 4.6.1 | `Fn.VERSION="4.6.1"` after the lodash mixin `{chain:!1}` |
| bbc.com | react | 18.1.0 | react-dom `version:"18.1.0"`, reconciler 18.1.0-next-22edb9f77 |
| britannica.com (jifo vendor) | lodash | 4.17.21 | `rp.VERSION="4.17.21"`; also the 4.17.21 template check |
| britannica.com (jifo vendor) | jquery | 1.12.3 | `var h="1.12.3"` used as `jquery:h` |
| eightsleep.com | react | 18.3.0-canary-3cfcbc5bc-20231018 | react-dom version (Next.js vendored canary, not an npm release) |
| eightsleep.com | three | 0.163.0 | `let r="163"` (REVISION) |
| espn.com | react | 15.7.0 (react-dom 15.6.2) | two ReactVersion modules: `"15.7.0"` and `"15.6.2"` |
| expedia.com | react | 17.0.2 | react-dom `version:"17.0.2"` |
| instagram.com | lodash | 4.17.15 | `c="4.17.15"` at the top of the lodash IIFE |
| instagram.com | react | 19.1.0-www-classic-9b042f9d-20250221 | Facebook-internal build (closest npm: 19.1.0) |
| mcdonalds.com (2nd file) | jquery | 3.6.1 | `jquery:"3.6.1"` (the clean GT has 1.12.4 from another file) |
| medicalnewstoday.com | react | 16.14.0 | react-dom and react-dom/server `version:"16.14.0"` |
| merriam-webster.com | vue | 2.7.14 | `Gn.version="2.7.14"` |
| merriam-webster.com | underscore | 1.13.6 | `var i="1.13.6"` before underscore's root detection |
| netflix.com | lodash | 4.17.21 | `ip.VERSION="4.17.21"` |
| nike.com | core-js | 2.6.12 | `{version:"2.6.12"}` (core-js 2 core module) |
| pinterest.com | react | 18.3.1 | react-dom `version:"18.3.1"` |
| tiktok.com | core-js | 3.38.0 | core-js shared store, version "3.38.0" |
| www.nhs.uk | core-js | 2.6.10 | `version:"2.6.10"` |
| yelp.com | react | 18.3.1 | react-dom `version:"18.3.1"` |

## Range only (no version string; tree-shaken modules)

| site | library | range | how |
|---|---|---|---|
| bbc, britannica (mendel), eightsleep, linkedin, merriam-webster (prebid), msn, nytimes, pinterest, quora, tiktok, weather, webmd, yelp, nfl | lodash | >= 4.16.5 | `[object AsyncFunction]` tag (4.16.5+); no template/VERSION to narrow further |
| eightsleep (klaviyo), foxnews | preact | ~10.26.4 - 10.29 | release-specific strings |
| healthline, medicalnewstoday | preact | ~10.12 - 10.28 | release-specific strings |
| microsoft, msn, nytimes, www.nhs.uk | preact | 8.2 - 8.5 | release-specific strings |
| usatoday | preact | 8.2 - 10.0.4 | release-specific strings |
| mayoclinic.org | bootstrap | 5.2.0 - 5.3.x | release-specific strings |
| weather.com | d3 | 5.8 - 7.9 | release-specific strings |
| yelp.com | d3 | 6.0 - 7.3 | release-specific strings |
| britannica, chase, merriam-webster, mlb | zepto | 1.2.0 (inferred) | inside Adobe at.js 2.3.0-2.11.4, banner `zepto.js (c) 2010-2016` (1.2.0 is the 2016 release) |
| apple, espn, rottentomatoes, walgreens, weather, yahoo | zepto | probably 1.2.0 | same at.js-style Zepto code, no banner |

## Not determinable / doubtful

| site | library | note |
|---|---|---|
| dictionary.com, thesaurus.com | lodash | no lodash release marker; the VERSION found is videojs-playlist 4.3.1 |
| fandom.com | lodash | no marker at all |
| youtube.com | d3 | no d3 marker (the hits are Polymer 3.5.0, hammer 2.0.2) |
| mlb.com | jquery-ui | only qTip2 using `ui-state-*` class names: jQuery UI code itself not visible |
| medlineplus.gov | jquery-ui | a jquery-ui-extensions autocomplete add-on; jQuery UI itself not in the file |
| bbc (ifvisible), britannica/usatoday (webfont), cbsnews/steam (closure library), mapquest (mapbox-gl), nih (isotope) | - | libraries outside our 26; no version string in the file |

## Property-order graph matching (scripts/hand/prop_graph.py)

Minifiers keep property names and their order. Graph per file: edges between consecutive property names; per release
the same from its code; score = the file's version-specific edges a release contains (best = candidates).
Validation: rows with a version marker: true version among the best in 11/14 (react excluded); clean ground truth:
96/137 (82% without react). React cannot be matched: the index has only the `react` package, the sites ship
react-dom (only the react 0.14 package contains DOM code, so 0.14 always wins).

| site | library | graph result (margin to next release) | string-literal range | verdict |
|---|---|---|---|---|
| bbc, eightsleep, nytimes, quora, weather | lodash | 4.17.21 - 4.18.1 (1-3 edges) | >= 4.16.5 | agree: 4.17.21+ |
| msn, nfl, pinterest, tiktok, webmd | lodash | 4.17.9 - 4.18.1 (1-3 edges) | >= 4.16.5 | agree: 4.17.9+ |
| britannica (mendel) | lodash | 4.17.5 - 4.18.1 | >= 4.16.5 | agree: 4.17.5+ |
| fandom | lodash | 4.14.1 - 4.15.0 (1 edge) | no marker | weak |
| yelp | lodash | 4.11.x (1 edge) | >= 4.16.5 | conflict: graph wrong |
| microsoft, msn | preact | 8.4.0 - 8.5.3 (1 edge) | 8.2 - 8.5 | agree: 8.4 - 8.5 |
| nytimes | preact | 8.2.x (2 edges) | 8.2 - 8.5 | agree: 8.2.x |
| www.nhs.uk | preact | 8.3.0, 8.3.1 (5 edges) | 8.2 - 8.5 | agree: 8.3.x |
| usatoday | preact | 10.3.0 - 10.3.2 (3 edges) | 8.2 - 10.0.4 | conflict |
| foxnews | preact | 10.18.x (4 edges) | 10.26 - 10.29 | conflict |
| healthline, medicalnewstoday | preact | 10.5.14 - 10.7.3 (1 edge) | 10.12 - 10.28 | conflict |
| eightsleep (klaviyo) | preact | 10.6.3 (5 edges) | 10.26 - 10.28 | conflict |
| weather | d3 | 5.14 - 5.16 (3 edges) | 5.8 - 7.9 | agree: 5.14 - 5.16 |
| yelp | d3 | 5.15 - 5.16 (1 edge) | 6.0 - 7.3 | conflict |
| youtube | d3 | 5.7.0 (1 edge) | (no d3 marker) | weak |
| mayoclinic | bootstrap | 5.0.0, 5.0.1 (3 edges) | 5.2 - 5.3 | conflict |
| mlb | jquery-ui | 1.9.2 (3 edges) | - | doubtful: probably qTip2, not jQuery UI |
| dictionary, thesaurus, linkedin, merriam-webster (prebid) | lodash | 0-5 edges | - | too little code to decide |
