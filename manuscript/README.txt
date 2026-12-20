Vanishing prefix corrections and sharp periods for Cloitre's V-toothpick kernel
Haobo Ma and Wenlin Zhang. CC BY 4.0.

Build with Tectonic 0.17.0 using "tectonic note.tex". The bibliography is
included. For a reproducible timestamp set SOURCE_DATE_EPOCH=1797638400.

Run "python3 verify.py" with Python 3.9 or later. The program simulates
first touches in the two finite triangles defining each coefficient.
It checks Cloitre's first three lists, the prefix shifts at the printed
indices, the one-unit difference in (1) for eight powers of two and the
binomial recurrence for degrees 1 through 15 at n = 0 through 16.

https://github.com/the-omega-institute/trureturing/blob/ca74b0147c8f6d0262f5ebc31b73b593a858eb4c/D5/S3/StatisticalMechanics/CellularAutomata/CloitreVToothpickPrefix.lean#L175
The declaration result proves vanishing of the prefix differences.
The all-index statement, least periods and recurrence have written proofs
in note.tex. The finite examples illustrate those results.
