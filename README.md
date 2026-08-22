# A-Twin-Gap-Existence-Conjecture
A Twin-Gap Existence Conjecture — constructive process on lower twin primes. Defines productive gaps and conjectures d(t) = o(t), implying infinitely many twin primes if true.

# Twin-Gap Constructive Generator

Python tools supporting the **Twin-Gap Existence Conjecture**.

This repository contains two scripts:

- `final.py` — interactive constructive generator of twin-prime chains via productive gaps
- `visualiser.py` — visualisation of generated chains (growth of \(t\), gap size, and the ratio \(d(t)/t\))

## The Conjecture (summary)

A positive even integer \(d\) is called a *productive gap* for a lower twin prime \(t\) when:

1. \(t + d\) is a lower twin prime  
2. \(2t + d + 1\) is a lower twin prime  
3. at least one of \(d-1\), \(d+1\) is prime

**Conjecture:** Every sufficiently large lower twin prime possesses a productive gap of size \(o(t)\).

If true, the associated map \(G(t) = 2t + d(t) + 1\) produces infinitely many twin primes.

## Requirements

- Python 3.9+
- `gmpy2` (recommended) or `sympy`
- `matplotlib` and `numpy` (for the visualiser)

```bash
pip install gmpy2 matplotlib numpy
# or
pip install sympy matplotlib numpy
