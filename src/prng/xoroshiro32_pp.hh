#ifndef __PRNG_XOROSHIRO32_PP_HH__
#define __PRNG_XOROSHIRO32_PP_HH__

#include <stdint.h>
#include "params/Xoroshiro32PP.hh"
#include "sim/sim_object.h"

namespace gem5
{
class Xoroshiro32PP : public SimObject
{
  private:
    uint16_t s[2];
    static inline uint16_t rotl(const uint16_t x, int k) {
        return (x << k) | (x >> (16 - k));
    }
  public:
    Xoroshiro32PP(const Xoroshiro32PPParams &params);
    uint16_t next();
    void startup() override;
};
} // namespace gem5
#endif
