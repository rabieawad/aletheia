# Version detection with known packages: debun-known

136 bundles, 160 instances (bundle, true package); 160 scored (package and its true version are indexed). Status: {'wrong': 120, 'correct': 40}.

As Aletheia's no-compartments mode: the bundle's packages are given, only the versions are found. Detected = every version tied for the top score.

| measure | % of scored instances |
|---|---|
| correct (true version among the detected) | 25.0 |
| correct and unique (only the true version detected) | 9.38 |
| top-1 version exact | 10.62 |
| correct major / minor | 78.75 / 38.12 |
| tied versions, mean / median | 3.11 / 1 |

Per instance: instances.csv; per bundle with the ranked versions: ../packages/<bundle>.json

## Wrong instances (first 30)

| bundle | package | true | detected | rank | credited units |
|---|---|---|---|---|---|
| aldi.us__www.aldi.us__typo3temp__assets__compressed__merged-33b86cc73850043b092521502f0cbd2b-min.1740636184.js | moment | 2.29.4 | 2.28.0 | 5 | 116 |
| allrecipes.com__secure.cdn.fastclick.net__js__pubcid__latest__pubcid.min.js | core-js | 3.6.4 | 3.11.0 3.11.1 3.11.2 3.11.3 3.12.0 3.12.1 3.13.0 3.13.1 3.14 | 18 | 72 |
| allrecipes.com__www.allrecipes.com__static__3.0.0__cache__eNqdVGuS2yAMvlAZZs-wf3sJGWSsVkBW4CTO6Stsz26ycWmmM3HQ60PoaUuFSs5GSJXR7hzTUOwv_X3MKMsP-2ikirkSUyUsZpiJq7lQncxfraMS5gyJmMEUJ5n5u5XL8ZQTplospYqSgK | jquery | 3.6.0 | 1.9.1 | 2 | 562 |
| apnews.com__apcdp.apnews.com__plugin__library__4d4ff48020e0349f90f1558ad1745b6f | jquery | 1.11.2 | 1.9.1 | 4 | 1007 |
| apple.com__www.apple.com__api-www__global-elements__global-header__v1__assets__globalheader.umd.js | preact | 10.10.6 | 10.11.2 | 17 | 113 |
| bankofamerica.com__www1.bac-assets.com__spa__widgets__global-search-public-widget__2.0.0__spa-assets__js__common-chunks__common-es6-components-e93f13cea47f3667f9e2.m.js | handlebars | 4.7.8 | 4.7.7 | 71 | 200 |
| bankofamerica.com__www1.bac-assets.com__spa__widgets__global-search-public-widget__2.0.0__spa-assets__js__common-chunks__common-es6-components-e93f13cea47f3667f9e2.m.js | jquery | 3.7.1 | 1.9.1 | 2 | 645 |
| bbc.com__cdn.optimizely.com__public__4621041136__s__bbcx_prod.js | lodash | 4.6.1 | 4.13.0 4.13.1 | 88 | 29 |
| bbc.com__cdn.privacy-mgmt.com__unified__wrapperMessagingWithoutDetection.js | core-js | 3.10.2 | 3.27.0 3.27.1 | 19 | 120 |
| bbc.com__static.bbci.co.uk__frameworks__requirejs__0.13.0__sharedmodules__require.js | requirejs | 2.0.5 | 2.0.6 | 2 | 107 |
| britannica.com__cdn.jifo.co__js__dist__bundle_vendor-e1f90d2f52a6509a2171-1-webpack.js | backbone | 1.2.3 | 1.4.0 | 7 | 97 |
| britannica.com__cdn.jifo.co__js__dist__bundle_vendor-e1f90d2f52a6509a2171-1-webpack.js | react | 17.0.2 | 18.3.0 | 26 | 101 |
| britannica.com__cdn.jifo.co__js__dist__embed_flex_viewer-9f95a0c8f0857ec47357-1-webpack.js | core-js | 3.1.3 | 3.50.0 3.51.0 | 138 | 795 |
| cbsnews.com__at.cbsi.com__lib__dist__prod__bidbarrel-cbsnews.min.js%3Fv%3D8de240724d7f6d8b5f54f62bb158c012 | core-js | 3.40.0 | 3.27.1 | 6 | 488 |
| cbsnews.com__disco.headliner.link__d__cbsnews__web__js__widget.js | react | 17.0.2 | 18.3.0 | 8 | 71 |
| cbsnews.com__www.cbsnews.com__fly__bundles__cbsnewscore__js-build__main.video-embed.js%3Fv%3D8de240724d7f6d8b5f54f62bb158c012 | riot | 3.13.2 | 10.1.6 | 47 | 172 |
| cbssports.com__at.cbsi.com__lib__dist__prod__bidbarrel-cbssports.min.js | core-js | 3.40.0 | 3.27.1 | 5 | 484 |
| cbssports.com__cdn.optimizely.com__js__20675180171.js | lodash | 4.6.1 | 4.13.0 4.13.1 | 88 | 29 |
| cbssports.com__sportsfly.cbsistatic.com__fly-0891__bundles__sportsmediajs__js-build__jquery.js | jquery | 1.8.3 | 1.9.1 | 5 | 525 |
| cbssports.com__sportsfly.cbsistatic.com__fly-0891__bundles__sportsmediajs__js-build__main.desktop.js | modernizr | 2.6.2 | 2.6.1 | 12 | 15 |
| cbssports.com__www.cbssports.com___next__static__chunks__main-b31503ca6016de48.js | react | 18.2.0 | 18.3.0 | 4 | 122 |
| chase.com__www.chase.com__c__020525__etc__designs__chase-ux__clientlibs__chase-ux__js__dist__index.min.js | underscore | 1.8.3 | 1.13.8 | 16 | 89 |
| chase.com__www.chase.com__c__020525__etc__designs__chase-ux__clientlibs__jquery__js__jquery.min.js | jquery | 1.12.2 | 1.9.1 | 2 | 533 |
| chase.com__www.chase.com__c__020525__etc__designs__chase-ux__clientlibs__require__js__require.min.js | requirejs | 2.1.15 | 2.1.21 | 6 | 35 |
| clevelandclinic.org__cdn.heapanalytics.com__js__heap-1538774254.js | lodash | 3.10.1 | 3.7.0 3.8.0 | 21 | 31 |
| clevelandclinic.org__code.jquery.com__jquery-3.0.0.min.js | jquery | 3.0.0 | 1.7.1 | 5 | 425 |
| craigslist.org__www.craigslist.org__static__www__browsePostings-2025-02-19-12-46-ed669cbe89d9fe3a601ba3e7e2490e618fa7bed7.js | jquery | 3.7.1 | 1.9.1 | 2 | 581 |
| craigslist.org__www.craigslist.org__static__www__browsePostings-2025-02-19-12-46-ed669cbe89d9fe3a601ba3e7e2490e618fa7bed7.js | jquery-ui | 1.14.1 | 1.9.2 | 45 | 1037 |
| dictionary.com__secure.cdn.fastclick.net__js__pubcid__latest__pubcid.min.js | core-js | 3.6.4 | 3.11.0 3.11.1 3.11.2 3.11.3 3.12.0 3.12.1 3.13.0 3.13.1 3.14 | 18 | 72 |
| dictionary.com__www.dictionary.com__vendor.6ca7aab4.js | react | 18.2.0 | 18.3.0 | 4 | 156 |
