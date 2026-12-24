# Simulation results

No simulation output (`m5out/`, stats, or logs) was present in the source
assignment, so nothing has been copied here. Per the honesty guideline,
simulation output has NOT been fabricated.

To capture real output, build gem5 with `src/prng/` integrated and run:

    build/X86/gem5.opt configs/xoroshiro_example.py

The `Xoroshiro32PP.startup()` hook emits a single verification sample via
`warn()` on startup, e.g.:

    Xoroshiro32PP initialized successfully. First generated sample: 0xABCD

Redirect gem5's stdout/stderr into this directory (`results/`) to keep a
record of a genuine run. Only the `startup()` sample is verified; no
BigCrush/PractRand statistical suite has been run.
