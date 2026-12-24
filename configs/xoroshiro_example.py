# Example gem5 run script for the Xoroshiro32PP SimObject.
#
# NOTE: This is an EXAMPLE script, not part of gem5 upstream. It shows how the
# custom Xoroshiro32PP SimObject (in src/prng/) is instantiated and run.
#
# Prerequisites:
#   1. Copy src/prng/ into <gem5-root>/src/prng/  (see README.md)
#   2. Build gem5: scons build/X86/gem5.opt -jN
#
# Usage:
#   build/X86/gem5.opt configs/xoroshiro_example.py

import m5
from m5.objects import *
from m5.util import addToPath

addToPath('../')

from common import SimpleOpts
from caches import *
from cpu import *

import argparse
parser = argparse.ArgumentParser()
SimpleOpts.add_options(parser)
args = parser.parse_args()

system = System()
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '1GHz'
system.clk_domain.voltage_domain = VoltageDomain()
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]

system.cpu = X86TimingSimpleCPU()

system.membus = SystemXBar()
system.cpu.icache_port = system.membus.cpu_side_ports
system.cpu.dcache_port = system.membus.cpu_side_ports
system.cpu.createInterruptController()
system.cpu.interrupts[0].pio = system.membus.mem_side_ports
system.cpu.interrupts[0].int_requestor = system.membus.cpu_side_ports
system.cpu.interrupts[0].int_responder = system.membus.mem_side_ports

system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports
system.system_port = system.membus.cpu_side_ports

# Instantiate the custom Xoroshiro32PP SimObject (32-bit state / 16-bit output).
system.prng = Xoroshiro32PP(seed=0x12345678)

root = Root(full_system=False, system=system)
m5.instantiate()

print("Running Xoroshiro32PP example simulation...")
exit_event = m5.simulate()
print("Exiting @ tick {} because {}".format(m5.curTick(), exit_event.getCause()))
