# Taguchi L8 Design-of-Experiments Analysis

A Python script for analyzing a Taguchi L8 study of three factors at two levels. It lays out the orthogonal array, takes one response per trial, and plots how the factors interact.

I wrote it for a class project and structured it so the same script can be reused for other design problems by changing the factor names and the results.

## What it does

1. Builds the L8 orthogonal array for three factors at two levels each.
2. Takes one measured response per trial.
3. Draws three interaction plots: A vs B, A vs D, and B vs D.
4. Draws a cube plot with the response written at each corner of the design space.

## Included example: spinal cord stimulation

The script comes set up with the example from the class project, which studies how three stimulation parameters affect the evoked compound action potential (ECAP) amplitude.

| Column | Factor | Unit |
| --- | --- | --- |
| A | Current amplitude | mA |
| B | Pulse width | µs |
| D | Electrode placement | mm |

The remaining columns of the array hold the interactions: C is A×B, E is A×D, F is B×D, and G is A×B×D.

Level 1 is the low setting and level 2 is the high setting.

| Trial | A | B | D | ECAP amplitude (µV) |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 8 |
| 2 | 1 | 1 | 2 | 6 |
| 3 | 1 | 2 | 1 | 18 |
| 4 | 1 | 2 | 2 | 14 |
| 5 | 2 | 1 | 1 | 20 |
| 6 | 2 | 1 | 2 | 16 |
| 7 | 2 | 2 | 1 | 35 |
| 8 | 2 | 2 | 2 | 28 |

## Requirements

- Python 3
- pandas, matplotlib, numpy
- seaborn 0.12 or newer

```
pip install pandas matplotlib numpy "seaborn>=0.12"
```

## How to run

Keep `TaguchiSCS.csv`, which holds the factor and level definitions, in the same folder as the script. Then run:

```
python FDATaguchi2.py
```

Two figure windows open: one with the three interaction plots and one with the cube plot.

## Reading the plots

- **Interaction plots:** each line is one level of the second factor. Lines that are close to parallel mean the two factors act independently. Lines that diverge or cross mean the effect of one factor depends on the level of the other.
- **Cube plot:** each corner is one trial. The three edges are factors B, A, and D, and the number at each corner is the response for that combination.

## Adapting it to another study

1. Replace the values in the `Results` list with your own eight responses, in trial order.
2. Change the factor names in the comments of the design matrix.
3. Change the titles and axis labels in the plotting section.

The array itself does not change, so any study with three two-level factors fits without other edits.

## Limitations

The script visualizes the results. It does not calculate main effects, signal-to-noise ratios, or an analysis of variance, and the plots show levels as 1 and 2 instead of the physical values.

## Author

William Chan Santos
