# Grid v2.0.0 checks

Run `python -B verify.py` at the repository root. The four scripts here require NetworkX, NumPy and SymPy. Their saved output is compared line by line. The [standalone package](../release/02-Grid-Prices-2.0.0-source.zip) includes the same scripts, outputs and the tested Python package versions.

| Script | What it checks |
|---|---|
| [real_capacity.py](real_capacity.py) | The 144-entry flow on page 29 and finite path tests |
| [lists_trees.py](lists_trees.py) | Adaptive placements, integer flows and supplier trees |
| [slabs_and_metrics.py](slabs_and_metrics.py) | Slabs, binary grid projections and product metrics |
| [stress.py](stress.py) | Additional finite examples and exponent calculations |
