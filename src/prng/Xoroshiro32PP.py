from m5.SimObject import SimObject
from m5.params import *

class Xoroshiro32PP(SimObject):
    type = 'Xoroshiro32PP'
    cxx_header = "prng/xoroshiro32_pp.hh"
    cxx_class = "gem5::Xoroshiro32PP"
    seed = Param.UInt32(0x12345678, "Initial 32-bit seed state for the PRNG")
