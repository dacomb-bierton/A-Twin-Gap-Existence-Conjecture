# Twin-Gap Constructive Generator

[![DOI](https://zenodo.org/badge/1342889594.svg)](https://doi.org/10.5281/zenodo.22058546)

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
```

## Usage

### Generator

```bash
python final.py --start 5 --steps 20 --theta 0.6 --out twin_gap_chain.csv
```

After the initial batch the script prompts:

```
Generate another 5 steps? [y/N]
```

### Visualiser

```bash
python visualiser.py twin_gap_chain.csv
```
![Twin-Gap Constructive Process](twin_gap_viz.png)

*Growth of \( t \), productive gap size, and the decay of \( d(t)/t \).*


## Related work

- Dacomb Bierton. *A Twin-Prime Propagation Conjecture*. Zenodo, August 2026.  
  https://doi.org/10.5281/zenodo.22040225

- Dacomb Bierton. *A Twin-Gap Existence Conjecture*. Zenodo, August 2026.

## Licence

This work is licensed under CC BY 4.0.  
See `LICENSE` for the full text.
