# gem5-xoroshiro32pp

Computer Architecture coursework (MTCS 102(P)): a custom gem5 SimObject
implementing the **xoroshiro32++** pseudo-random number generator, plus the lab
analysis in `docs/aca_xoroshiro_lab_report.pdf` (a separate xoroshiro64**
implementation — do not conflate the two algorithms).

## What xoroshiro32++ is

xoroshiro32++ is a **non-cryptographic** PRNG built from XOR, rotate, shift, and
add operations. It maintains a 32-bit state (two 16-bit words) and emits a
16-bit output per step. Because it is small, fast, and stateless apart from its
two-word state, it is suitable for lightweight hardware/simulation experiments
(e.g. as a gem5 SimObject), but it is **not** suitable for cryptographic use.

## Components

1. **gem5 SimObject — xoroshiro32++** (`src/prng/`)
   - `Xoroshiro32PP.py` — SimObject parameter declaration (`seed`)
   - `xoroshiro32_pp.hh` / `xoroshiro32_pp.cc` — C++ implementation
   - State: two `uint16_t` words `s[0]`, `s[1]` (32-bit state total)
   - Output: 16-bit value `rotl(s0 + s1, 9) + s0` (non-linear `++` scrambler)
   - Zero-seed guard: constructor sets `s[0] = 0x1` if both words are zero
   - `startup()` verification: emits one sample via `warn()` at initialization

2. **MTCS 102(P) lab report** — analyzes **xoroshiro64** (`**` C impl.)
   - GCC `-E`/`-S`/`-c` inspection
   - Compiler Explorer multi-ISA instruction-count comparison
   - ISAs compared: RISC-V, ARM, MIPS64, x86-64
   - See `docs/aca_xoroshiro_lab_report.pdf`

These are **different algorithms** (xoroshiro32++ vs xoroshiro64**) and should
not be conflated.

## gem5 version

Built against gem5 `stable` branch, tag `v23.0.0.1`, commit `af72b9ba58`
("misc: Update RELEASE-NOTES.md for v23.0.0.1 hotfix").

## Integration & build steps (reproducible)

1. Copy `src/prng/` into `<gem5-root>/src/prng/`.
2. Build gem5:
       scons build/X86/gem5.opt -jN
   The `src/prng/SConscript` registers the SimObject only when
   `env['CONF']['PROTOCOL'] != 'None'`.
3. Run the example config:
       build/X86/gem5.opt configs/xoroshiro_example.py
4. Check output for the `startup()` warn line:
       Xoroshiro32PP initialized successfully. First generated sample: 0x....

## Verified vs. not tested (honest scope)

Verified:
- Source files follow gem5 SimObject conventions
- `startup()` emits one verification sample via `warn()`
- Zero-seed guard present in constructor

Not tested:
- No full gem5 build executed in this environment
- No BigCrush / PractRand statistical suite run
- `startup()` emits only a single sample; no long-sequence output captured
- No `m5out/` stats or logs included (none were present; none fabricated)

## Results

`results/` contains no simulated output — no `m5out/`, stats, or logs were
present, and none have been fabricated. To capture real output, run the example
config above and redirect gem5's stdout/stderr into `results/`.
