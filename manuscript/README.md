# Proof of Alekseyev's zero-diagonal Zarankiewicz conjecture

Haobo Ma and Wenlin Zhang. CC BY 4.0.

Build the note from `note.tex` with `tectonic note.tex` (Tectonic 0.17.0) or
run `pdflatex note.tex` twice with the standard packages in its preamble.
The bibliography is included in `note.tex`.

Run `python3 verify.py` with Python 3.10 or newer. It checks the displayed
order-eight matrix and nine diagonal-weight witnesses against `note.tex`.
It enumerates square orders 1–4 and rectangles of sizes 2 × 3, 2 × 4,
2 × 5, 3 × 4 and 3 × 5 for the zero-transversal criterion and extremal
weights, and checks the diagonal weights of all order-three extremizers.
The note gives the general written proofs and links the Lean declaration
that proves the three-way equality for all square orders at least 3.
