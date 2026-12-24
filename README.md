# ECO346 Lab Exam | FA24-BED-101

Code: `code/lab.py` (Python). Run from the repository root.

## W1: 2018 beside 2023

- Map units with a 2018 value (`ISO_A3_EH`): **171**
- Kenya in 2018: **0.80%** (2023: 4.53%)

![W1](figures/w1_solar_2018_vs_2023.svg)

I was right: 2018 is much paler, and Kenya was 0.80% against 4.53% in 2023. Units below 5% numbered 154 of 171 in 2018, against 111 of 169 in 2023. I should not assume universal growth: 14 of 169 comparable units had higher shares in 2018. The Chapter 7 idea is a shared color scale: identical palettes and limits make each color mean the same value, so differences between maps reflect data rather than rescaling.

## D2: five and seven Fisher-Jenks classes

- Seven-class breaks (minimum 0.66%): **4.73, 10.44, 16.86, 23.87, 31.97, 41.10, 58.78**
- Dera Bugti: class **5 of 7** (class 4 of 5)

![D2](figures/d2_fisherjenks_5_vs_7.svg)

I was right: Dera Bugti moved to class 5 of 7. Its 31.86% share did not change; only the grouping did. It remains just below the 31.97% break, while the five districts above it now split into two classes of three and two districts. The Chapter 7 idea is classification: the number of classes and their breaks shape the visible pattern. Seven classes show more detail, but neighboring colors are harder to distinguish and small-sample uncertainty remains.
