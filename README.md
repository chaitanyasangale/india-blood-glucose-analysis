# High blood sugar or medication use across India

[Official IIPS NFHS-6 fact sheets, May 2026](https://nhm.gov.in/New-Update-2025-26/NFHS-6-factsheet.pdf). This AI-assisted educational analysis uses items 80 and 83. Each record represents a sex and a geography. There are no individual health records. Manipur was outside the survey.

![Comparison of published regional estimates](comparison.svg)

## Reproduce

Run `python analyse.py` with Python 3.10 or newer. No packages or network connection are needed. It validates the data, prints mean absolute errors and regenerates results.csv and comparison.svg. The PDF is a static reference report.

## Reading the data

The input indicators.csv contains the published urban, rural and total percentages for 2023–24 and prior total for 2019–21. pdf_page is the 1-based PDF viewer page. The small_rural flag identifies parenthesised Chandigarh estimates based on 25–49 unweighted cases. Values were extracted from PDF text and transcribed from images for pages 33, 109–137 at intervals of four, 143, 151, 159 and 163. Check India on page 28 and Maharashtra on page 85.

The outcome is random blood sugar above 140 mg/dL or use of medication to control blood sugar for ages 15+. The national estimate comes from the published India sheet. Do not average state percentages to reconstruct it.

Change equals total minus prior. Gap equals urban minus rural. Both use percentage points. For each sex, linear is the held-out ordinary least squares estimate from earlier totals. Shift adds the median change in the training regions to the held-out earlier total. India has blank model columns by design. Mean absolute error gives each surveyed region one vote. This is a missing-region exercise, not a future forecast or medical tool. There are no age-specific or individual causal conclusions.
