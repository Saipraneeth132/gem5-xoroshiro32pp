#include "prng/xoroshiro32_pp.hh"
#include "base/trace.h"
#include "debug/Exec.h"

namespace gem5
{
Xoroshiro32PP::Xoroshiro32PP(const Xoroshiro32PPParams &params)
    : SimObject(params)
{
    uint32_t init_seed = params.seed;
    s[0] = init_seed & 0xFFFF;
    s[1] = (init_seed >> 16) & 0xFFFF;
    if (s[0] == 0 && s[1] == 0) { s[0] = 0x1; }
}

uint16_t Xoroshiro32PP::next()
{
    const uint16_t s0 = s[0];
    uint16_t s1 = s[1];
    uint16_t result = rotl(s0 + s1, 9) + s0;
    s1 ^= s0;
    s[0] = rotl(s0, 5) ^ s1 ^ (s1 << 3);
    s[1] = rotl(s1, 10);
    return result;
}

void Xoroshiro32PP::startup()
{
    uint16_t test_val = next();
    warn("Xoroshiro32PP initialized successfully. First generated sample: 0x%04X\n", test_val);
}
} // namespace gem5
