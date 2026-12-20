# run-se.py - run your own statically linked program on gem5 in SE mode
#
# usage (from the gem5 directory):
#   ./build/ALL/gem5.opt run-se.py <binary> [--isa x86|arm] [--cores N]
#                                   [--cpu atomic|timing|o3] [--options "args"]
#
# examples:
#   ./build/ALL/gem5.opt run-se.py ~/gem5-tests/matmul.x86 --options "16"
#   ./build/ALL/gem5.opt run-se.py ~/gem5-tests/matmul.arm --isa arm --options "16"
#   ./build/ALL/gem5.opt run-se.py ~/gem5-tests/matmul_pthread.x86 --cores 4 --options "16 4"

import argparse

from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.cachehierarchies.classic.private_l1_shared_l2_cache_hierarchy import (
    PrivateL1SharedL2CacheHierarchy,
)
from gem5.components.memory.single_channel import SingleChannelDDR3_1600
from gem5.components.processors.cpu_types import CPUTypes
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.isas import ISA
from gem5.resources.resource import BinaryResource
from gem5.simulate.simulator import Simulator

parser = argparse.ArgumentParser(description="Run a static binary in SE mode.")
parser.add_argument("binary", help="path to a statically linked program")
parser.add_argument("--isa", choices=["x86", "arm"], default="x86")
parser.add_argument("--cores", type=int, default=1,
                    help="number of cores (must be >= number of threads)")
parser.add_argument("--cpu", choices=["atomic", "timing", "o3"], default="timing")
parser.add_argument("--options", default="", help='program arguments, e.g. "16 4"')
args = parser.parse_args()

isa = {"x86": ISA.X86, "arm": ISA.ARM}[args.isa]
cpu = {"atomic": CPUTypes.ATOMIC, "timing": CPUTypes.TIMING, "o3": CPUTypes.O3}[args.cpu]

processor = SimpleProcessor(cpu_type=cpu, num_cores=args.cores, isa=isa)
cache_hierarchy = PrivateL1SharedL2CacheHierarchy(
    l1d_size="32KiB", l1i_size="32KiB", l2_size="512KiB"
)
memory = SingleChannelDDR3_1600("1GiB")

board = SimpleBoard(
    clk_freq="3GHz",
    processor=processor,
    memory=memory,
    cache_hierarchy=cache_hierarchy,
)

board.set_se_binary_workload(
    BinaryResource(local_path=args.binary),
    arguments=args.options.split(),
)

simulator = Simulator(board=board)
simulator.run()
print(f"Exiting @ tick {simulator.get_current_tick()} because {simulator.get_last_exit_event_cause()}")
