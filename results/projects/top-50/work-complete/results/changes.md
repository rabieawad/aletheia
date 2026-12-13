# Detection: original index vs completed index

| Mode | Index | Instances | Correct maj/min/patch % | Correct & unique % | Tied mean | Tied median |
|---|---|---|---|---|---|---|
| compartments | original | 359 | 92.76 / 85.79 / 83.01 | 28.13 | 20.16 | 3.0 |
| compartments | completed | 361 | 92.52 / 85.6 / 82.55 | 27.98 | 20.63 | 3 |
| no-compartments | original | 440 | 86.82 / 73.86 / 69.77 | 28.64 | 10.8 | 2 |
| no-compartments | completed | 443 | 86.46 / 73.81 / 69.53 | 28.44 | 11.16 | 2 |

## compartments: 36 instances changed

30x correct, 1x correct -> wrong, 1x (not in run) -> no_compartments, 1x true_version_not_indexed -> correct, 1x (not in run) -> wrong, 1x (not in run) -> not_indexed_or_not_found, 1x wrong

| Package | True version | Bundle | Status before | Status after | Tied before | Tied after |
|---|---|---|---|---|---|---|
| @adrop/ads-web-sdk | 1.4.0 | @adrop+ads-web-sdk@1.4.0 | correct | wrong | 2 | 1 |
| htm | 3.1.1 | @algolia+autocomplete-js@1.19.13 | correct | correct | 1 | 2 |
| @blotoutio/providers-blotout-wallet-sdk | 1.78.0 | @blotoutio+providers-blotout-wallet-sdk@1.78.0 | correct | correct | 54 | 55 |
| @blotoutio/providers-consentiq-sdk | 1.78.0 | @blotoutio+providers-consentiq-sdk@1.78.0 | correct | correct | 35 | 36 |
| @blotoutio/providers-facebook-sdk | 1.78.0 | @blotoutio+providers-facebook-sdk@1.78.0 | correct | correct | 53 | 54 |
| @blotoutio/providers-google-ads-clicks-sdk | 1.78.0 | @blotoutio+providers-google-ads-clicks-sdk@1.78.0 | correct | correct | 56 | 57 |
| @blotoutio/providers-google-analytics-4-sdk | 1.78.0 | @blotoutio+providers-google-analytics-4-sdk@1.78.0 | correct | correct | 56 | 57 |
| @blotoutio/providers-klaviyo-sdk | 1.78.0 | @blotoutio+providers-klaviyo-sdk@1.78.0 | correct | correct | 237 | 238 |
| @blotoutio/providers-tiktok-sdk | 1.78.0 | @blotoutio+providers-tiktok-sdk@1.78.0 | correct | correct | 239 | 240 |
| @clerk/shared | 4.51.0 | @clerk+ui@1.47.0 | correct | correct | 27 | 29 |
| @clerk/ui | 1.47.0 | @clerk+ui@1.47.0 | correct | correct | 23 | 25 |
| @pine-ds/icons | 10.8.1 | @pine-ds+icons@10.8.1 | correct | correct | 4 | 18 |
| @scandit/web-datacapture-barcode | 8.7.3 | @scandit+web-datacapture-barcode@8.7.3 | correct | correct | 14 | 16 |
| @scandit/web-datacapture-core | 8.7.3 | @scandit+web-datacapture-barcode@8.7.3 | correct | correct | 68 | 70 |
| @scandit/web-datacapture-core | 8.7.3 | @scandit+web-datacapture-core@8.7.3 | correct | correct | 68 | 70 |
| @splinetool/runtime | 2.0.229 | @splinetool+runtime@2.0.229 | (not in run) | no_compartments | 0 | 0 |
| @videojs/core | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 5 | 6 |
| @videojs/element | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @videojs/html | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @videojs/media | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @videojs/store | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @videojs/utils | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @zonos/elements | 1.5.5 | @zonos+elements@1.5.5 | correct | correct | 179 | 232 |
| intl-tel-input | 29.5.12 | intl-tel-input@29.5.12 | correct | correct | 15 | 16 |
| lottie-web | 5.13.0 | lottie-web@5.13.0 | true_version_not_indexed | correct | 1 | 1 |
| lucide-static | 1.86.0 | lucide-static@1.86.0 | correct | correct | 575 | 659 |
| media-chrome | 4.19.5 | media-chrome@4.19.5 | (not in run) | wrong | 0 | 6 |
| react | 19.3.1 | media-chrome@4.19.5 | (not in run) | not_indexed_or_not_found | 0 | 0 |
| @iconify/utils | 3.1.7 | mermaid@12.4.1 | correct | correct | 11 | 12 |
| simple-icons | 16.39.0 | simple-icons@16.39.0 | wrong | wrong | 37 | 38 |
| uikit | 3.25.31 | uikit@3.25.31 | correct | correct | 2 | 3 |
| @vue/runtime-dom | 3.5.46 | vue-tel-input@9.9.2 | correct | correct | 3 | 4 |
| vue | 3.5.46 | vue-tel-input@9.9.2 | correct | correct | 340 | 341 |
| @vue/runtime-dom | 3.5.46 | vue@3.5.46 | correct | correct | 3 | 4 |
| vue | 3.5.46 | vue@3.5.46 | correct | correct | 340 | 341 |
| yandex-metrica-watch | 1.458.0 | yandex-metrica-watch@1.458.0 | correct | correct | 4 | 6 |

## no-compartments: 28 instances changed

22x correct, 2x (not in run) -> wrong, 2x wrong, 1x (not in run) -> not_indexed_or_not_found, 1x true_version_not_indexed -> correct

| Package | True version | Bundle | Status before | Status after | Tied before | Tied after |
|---|---|---|---|---|---|---|
| htm | 3.1.1 | @algolia+autocomplete-js@1.19.13 | correct | correct | 1 | 2 |
| @blotoutio/edgetag-sdk-browser | 1.78.0 | @blotoutio+edgetag-sdk-browser@1.78.0 | correct | correct | 4 | 5 |
| @blotoutio/providers-blotout-wallet-sdk | 1.78.0 | @blotoutio+providers-blotout-wallet-sdk@1.78.0 | correct | correct | 54 | 55 |
| @blotoutio/providers-consentiq-sdk | 1.78.0 | @blotoutio+providers-consentiq-sdk@1.78.0 | correct | correct | 35 | 36 |
| @blotoutio/providers-facebook-sdk | 1.78.0 | @blotoutio+providers-facebook-sdk@1.78.0 | correct | correct | 53 | 54 |
| @blotoutio/providers-google-ads-clicks-sdk | 1.78.0 | @blotoutio+providers-google-ads-clicks-sdk@1.78.0 | correct | correct | 56 | 57 |
| @blotoutio/providers-google-analytics-4-sdk | 1.78.0 | @blotoutio+providers-google-analytics-4-sdk@1.78.0 | correct | correct | 56 | 57 |
| @blotoutio/providers-klaviyo-sdk | 1.78.0 | @blotoutio+providers-klaviyo-sdk@1.78.0 | correct | correct | 237 | 238 |
| @blotoutio/providers-tiktok-sdk | 1.78.0 | @blotoutio+providers-tiktok-sdk@1.78.0 | correct | correct | 239 | 240 |
| @pine-ds/icons | 10.8.1 | @pine-ds+icons@10.8.1 | correct | correct | 4 | 18 |
| @scandit/web-datacapture-barcode | 8.7.3 | @scandit+web-datacapture-barcode@8.7.3 | correct | correct | 14 | 16 |
| @scandit/web-datacapture-core | 8.7.3 | @scandit+web-datacapture-barcode@8.7.3 | correct | correct | 68 | 70 |
| @scandit/web-datacapture-core | 8.7.3 | @scandit+web-datacapture-core@8.7.3 | correct | correct | 68 | 70 |
| @splinetool/runtime | 2.0.229 | @splinetool+runtime@2.0.229 | (not in run) | not_indexed_or_not_found | 0 | 0 |
| @videojs/core | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 5 | 6 |
| @videojs/element | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @videojs/media | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 8 | 9 |
| @videojs/store | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @videojs/utils | 10.7.1 | @videojs+html@10.7.1 | correct | correct | 10 | 11 |
| @zonos/elements | 1.5.5 | @zonos+elements@1.5.5 | correct | correct | 179 | 232 |
| intl-tel-input | 29.5.12 | intl-tel-input@29.5.12 | correct | correct | 15 | 16 |
| lottie-web | 5.13.0 | lottie-web@5.13.0 | true_version_not_indexed | correct | 1 | 1 |
| lucide-static | 1.86.0 | lucide-static@1.86.0 | correct | correct | 575 | 659 |
| media-chrome | 4.19.5 | media-chrome@4.19.5 | (not in run) | wrong | 0 | 5 |
| react | 19.3.1 | media-chrome@4.19.5 | (not in run) | wrong | 0 | 4 |
| schema-utils | 4.8.5 | prebid.js@11.55.0 | wrong | wrong | 31 | 32 |
| simple-icons | 16.39.0 | simple-icons@16.39.0 | wrong | wrong | 37 | 38 |
| uikit | 3.25.31 | uikit@3.25.31 | correct | correct | 2 | 3 |
