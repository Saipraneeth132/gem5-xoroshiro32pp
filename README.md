# gem5-xoroshiro32pp

Custom gem5 SimObject implementing **xoroshiro32++**, plus the MTCS 102(P)
Advanced Computer Architecture lab analysis. This repo contains only the files
I wrote or configured — no gem5 upstream source tree and no build artifacts.

## Components (keep these distinct)

1. **gem5 SimObject** — `xoroshiro32++` (16-bit words / 32-bit state)
   - `src/prng/Xoroshiro32PP.py` — SimObject parameter declaration (`seed`)
   - `src/prng/xoroshiro32_pp.hh` / `xoroshiro32_pp.cc` — C++ implementation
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
   `env['CONF']['PROTOCOL'] != 'None'` (see the guard at the top of the file).
3. Run the example config:
       build/X86/gem5.opt configs/xoroshiro_example.py
4. Check output for the `startup()` warn line:
       Xoroshiro32PP initialized successfully. First generated sample: 0x....

## Scope notes (verified vs. not tested)

Verified:
- Source files compile-conformant with gem5 SimObject conventions
- `startup()` emits one verification sample via `warn()`
- Zero-seed guard present in constructor
- `src/prng/` identical between the two source locations (SHA256 match)

Not tested:
- No full gem5 build executed in this environment
- No BigCrush / PractRand statistical suite run
- `startup()` emits only a single sample; no long-sequence output captured
- No `m5out/` stats or logs included (none were present; none fabricated)
