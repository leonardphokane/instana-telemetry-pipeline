$code = @'
from pathlib import Path
import nbformat as nbf

nb_path = Path("phase2_labs/lab_d5/D5_timeseries.ipynb")
nb = nbf.read(nb_path, as_version=4)

for cell in nb.cells:
    if cell.cell_type == "code":
        cell.source = (
            cell.source
            .replace(
                "lat = np.maximum(5, base + wave + rng_gen.normal(0, 5, len(rng)))",
                "lat = np.asarray(np.maximum(5.0, base + wave + rng_gen.normal(0, 5, len(rng))), dtype=float)",
            )
            .replace(
                "calls = np.maximum(10, (100 + 30 * np.sin(2 * np.pi * rng.hour / 24) + rng_gen.normal(0, 8, len(rng))).astype(int))",
                "calls = np.asarray(np.maximum(10, (100 + 30 * np.sin(2 * np.pi * rng.hour / 24) + rng_gen.normal(0, 8, len(rng))).astype(int)), dtype=int)",
            )
            .replace(
                "errs = rng_gen.binomial(calls, 0.01)",
                "errs = np.asarray(rng_gen.binomial(calls, 0.01), dtype=int)",
            )
        )

nbf.write(nb, nb_path)
print("Patched D5_timeseries.ipynb directly")
'@

Set-Content -Path "patch_d5.py" -Value $code -Encoding UTF8