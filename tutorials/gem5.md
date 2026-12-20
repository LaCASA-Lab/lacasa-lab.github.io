---
layout: page
title: Getting Started with gem5
subtitle: "Build the simulator, run your first programs,<br>and look inside the simulated machine"
permalink: /tutorials/gem5/
---

{% assign files = '/assets/gem5/' | relative_url %}

<style>
  .wide { position: relative; width: 96vw; left: 50%; margin-left: -48vw; }
  .info-box { background: #178dab; color: #fff; border-radius: 8px; padding: 1rem;
              text-align: center; font-size: 1.15rem; }
  .info-box strong { color: #fff; }
  .toc { position: sticky; top: 1rem; }
  .toc ol { margin-left: 1.2rem !important; margin-top: .25rem !important; }
  .toc li { margin: .15rem 0 !important; }
  .toc a { color: #0f6f87; }
  .tut h2 { border-bottom: 2px solid #178dab; padding-bottom: .3rem; margin-top: 2.5rem !important; }
  .tut h2:first-child { margin-top: 0 !important; }
  .tut pre { border-radius: 6px; }
  .tut details { margin: .5rem 0 1.25rem; }
  .tut summary { cursor: pointer; color: #0f6f87; font-size: .9rem; }
  .note { background: #e3f4f8; border-left: 4px solid #178dab; padding: .8rem 1rem; margin: 1rem 0; border-radius: 0; }
  .warn { background: #fff6e0; border-left: 4px solid #e0a100; padding: .8rem 1rem; margin: 1rem 0; border-radius: 0; }
</style>

<div class="wide">

  <div class="columns mb-4">
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Intermediate</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 3–5 hours (build ≈ 1–2 h)</div></div>
    <div class="column"><div class="info-box"><strong>Platform:</strong> Linux (Ubuntu 24.04)</div></div>
  </div>

  <div class="columns">

    <div class="column is-3">
      <div class="toc">
        <p><strong>On this page</strong></p>
        <ol>
          <li><a href="#what">What is gem5?</a></li>
          <li><a href="#install">Install the tools</a></li>
          <li><a href="#build">Download and build gem5</a></li>
          <li><a href="#hello">Your first simulation</a></li>
          <li><a href="#own">Run your own programs</a></li>
          <li><a href="#threads">Multithreaded programs</a></li>
          <li><a href="#fs">Full-system simulation</a></li>
          <li><a href="#trace">Tracing and statistics</a></li>
          <li><a href="#changes">What changed since 2013</a></li>
          <li><a href="#files">Downloads</a></li>
        </ol>
        <p class="is-size-7 mt-4">Based on the LaCASA gem5 tutorials by Aleksandar Milenković (2013–2014),
        updated for current gem5 (v25.x).</p>
      </div>
    </div>

    <div class="column is-9 tut" markdown="1">

<div class="warn"><strong>Draft — being tested.</strong> This tutorial was updated for current gem5 releases and
is being checked step by step on a lab machine. If a command fails for you, let us know.</div>

## 1. What is gem5? {#what}

[gem5](https://www.gem5.org) is a modular, open-source simulator for computer architecture research. It models
both the whole system (CPUs, caches, memory, devices) and the microarchitecture of the processor, and it can
simulate several instruction sets (x86, Arm, RISC-V, and others).

gem5 runs in two modes:

| Mode | What it simulates | Use it for |
|---|---|---|
| **Syscall emulation (SE)** | Only your program. System calls are handled by gem5 itself. | Running single programs quickly; most course work |
| **Full system (FS)** | A complete machine that boots a real Linux kernel and disk image | OS effects, multicore workloads, device behavior |

This tutorial starts with SE mode and ends with a full-system run.

## 2. Install the tools {#install}

These steps are for **Ubuntu 24.04**. gem5 needs GCC 11 or newer (or Clang 14 or newer), Python 3.10 or newer,
and SCons 4.0 or newer.

```bash
sudo apt update
sudo apt install build-essential git m4 scons zlib1g zlib1g-dev \
    libprotobuf-dev protobuf-compiler libprotoc-dev libgoogle-perftools-dev \
    python3-dev libboost-all-dev pkg-config libhdf5-dev libpng-dev libelf-dev
```

To compile your own programs for the **Arm** ISA, also install a cross-compiler:

```bash
sudo apt install gcc-aarch64-linux-gnu
```

<div class="note">For other Linux versions, see the official list of dependencies on the
<a href="https://www.gem5.org/documentation/general_docs/building">gem5 building page</a>.</div>

## 3. Download and build gem5 {#build}

Clone the source code:

```bash
cd ~
git clone https://github.com/gem5/gem5
cd gem5
```

Build gem5. The `ALL` target includes every ISA, so one build covers both x86 and Arm:

```bash
scons build/ALL/gem5.opt -j $(nproc)
```

<div class="warn">The first build can take <strong>1–2 hours</strong> and uses a lot of memory. If the build
runs out of memory (the machine freezes or the build is "killed"), use fewer jobs, for example
<code>-j 2</code>.</div>

When it finishes, the simulator is at `build/ALL/gem5.opt`. The name has two parts:

- **The ISA:** `ALL` (recommended), or a single one such as `X86`, `ARM`, `RISCV`. A single-ISA build is
  faster to compile, for example `scons build/X86/gem5.opt`.
- **The variant:**
  - `gem5.debug`: no optimization; easiest to debug, but much slower.
  - `gem5.opt`: optimized, with debug tracing and checks. **Use this one.**
  - `gem5.fast`: fastest; tracing and checks compiled out.

Check that it works:

```bash
./build/ALL/gem5.opt --help
```

## 4. Your first simulation {#hello}

gem5 is controlled by **Python configuration scripts** that describe the simulated machine. The modern way to
write them is the **gem5 standard library**. Create a file `hello-world.py` in the `gem5` folder:

```python
from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.cachehierarchies.classic.no_cache import NoCache
from gem5.components.memory.single_channel import SingleChannelDDR3_1600
from gem5.components.processors.cpu_types import CPUTypes
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.isas import ISA
from gem5.resources.resource import obtain_resource
from gem5.simulate.simulator import Simulator

# The machine: one simple x86 core at 3 GHz, no caches, 1 GiB of memory
processor = SimpleProcessor(cpu_type=CPUTypes.ATOMIC, num_cores=1, isa=ISA.X86, clk_freq="3GHz")
board = SimpleBoard(
    clk_freq="3GHz",
    processor=processor,
    memory=SingleChannelDDR3_1600("1GiB"),
    cache_hierarchy=NoCache(),
)

# The program: a prebuilt "hello world" from gem5 Resources (downloaded automatically)
board.set_se_binary_workload(obtain_resource("x86-hello64-static"))

Simulator(board=board).run()
```

Run it:

```bash
./build/ALL/gem5.opt hello-world.py
```

Among gem5's own messages you should see the program's output:

```text
Hello world!
```

<details><summary>Alternative: the classic se.py script (as in the 2013 tutorial)</summary>
<p>The old example scripts still ship with gem5, but they are deprecated and will be removed in a future release.
Use them only to compare with the original tutorial:</p>
<pre><code>./build/ALL/gem5.opt configs/deprecated/example/se.py \
    --cmd=tests/test-progs/hello/bin/x86/linux/hello</code></pre>
</details>

## 5. Run your own programs {#own}

We use a small matrix-multiplication program, [`matmul.c`]({{ files }}matmul.c). It takes the matrix size as its
argument and prints a checksum of the result.

### Compile the program

gem5's SE mode needs **statically linked** programs, so always add `-static`:

```bash
mkdir -p ~/gem5-tests && cd ~/gem5-tests
# download matmul.c, matmul_pthread.c and run-se.py from the Downloads section into this folder

gcc -static -O3 -o matmul.x86 matmul.c                      # for x86
aarch64-linux-gnu-gcc -static -O3 -o matmul.arm matmul.c    # for Arm (64-bit)
```

Try it natively first. It should print `matmul n=16 checksum=24296`:

```bash
./matmul.x86 16
```

### Run it on gem5

The script [`run-se.py`]({{ files }}run-se.py) builds a simple machine (cores, L1 and L2 caches, memory) and runs
any static program on it. Copy it into the `gem5` folder, then:

```bash
cd ~/gem5
./build/ALL/gem5.opt run-se.py ~/gem5-tests/matmul.x86 --options "16"
./build/ALL/gem5.opt run-se.py ~/gem5-tests/matmul.arm --isa arm --options "16"
```

Options of `run-se.py`:

| Option | Meaning | Default |
|---|---|---|
| `--isa x86` or `--isa arm` | Instruction set of the program | `x86` |
| `--cpu atomic`, `timing` or `o3` | CPU model: fastest, simple timing, or detailed out-of-order | `timing` |
| `--cores N` | Number of cores | `1` |
| `--options "..."` | Arguments passed to your program | none |

<details><summary>Show example output</summary>
<pre><code>gem5 Simulator System.  https://www.gem5.org
gem5 is copyrighted software; use the --copyright option for details.
...
matmul n=16 checksum=24296
Exiting @ tick ... because exiting with last active thread context</code></pre>
</details>

The results are written to the `m5out` folder. The most important file is `m5out/stats.txt` (see
[Tracing and statistics](#trace)).

## 6. Multithreaded programs {#threads}

The 2013 tutorial needed a special thread library, **m5threads**. That project was archived in 2023, and current
gem5 can run ordinary statically linked pthread programs in SE mode.

Compile [`matmul_pthread.c`]({{ files }}matmul_pthread.c) (arguments: matrix size and number of threads):

```bash
cd ~/gem5-tests
gcc -static -O3 -pthread -o matmul_pthread.x86 matmul_pthread.c
```

Run it with **at least as many cores as threads**:

```bash
cd ~/gem5
./build/ALL/gem5.opt run-se.py ~/gem5-tests/matmul_pthread.x86 --cores 4 --options "16 4"
```

<div class="warn"><strong>SE mode has no thread scheduler.</strong> Each thread needs its own core, so
<code>--cores</code> must be at least the number of threads. SE mode also does not implement every system call
that threading libraries use. For serious multicore experiments, the gem5 developers recommend
<a href="#fs">full-system mode</a>.</div>

## 7. Full-system simulation {#fs}

In full-system mode gem5 boots a real Linux kernel on a simulated machine. gem5 includes a ready-made example
that downloads a kernel and an Ubuntu disk image automatically from gem5 Resources:

```bash
cd ~/gem5
./build/ALL/gem5.opt configs/example/gem5_library/x86-ubuntu-run.py
```

<div class="note">The example boots Linux using <strong>KVM</strong> (the host's real CPU) and then switches to a
simulated CPU. KVM works only on an x86 Linux host where you have access to <code>/dev/kvm</code>. Without it,
the boot runs on a simulated CPU, which is much slower (tens of minutes or more).</div>

### Connect to the simulated machine's terminal

The console output is also saved in `m5out/system.pc.com_1.device`. To interact with the running system, build
the `m5term` tool and connect to it from a second terminal window:

```bash
cd ~/gem5/util/term
make
./m5term localhost 3456
```

Port 3456 is the default. If it is busy, gem5 uses the next free port and prints it when the simulation starts.

Inside the simulated Linux, the `m5` utility controls the simulator:

```bash
m5 checkpoint    # save a checkpoint you can restore later
m5 exit          # end the simulation
```

## 8. Tracing and statistics {#trace}

### Instruction traces

The `--debug-flags` option prints what happens inside the simulator. `Exec` shows every executed instruction.
Debug options go **before** the script name:

```bash
./build/ALL/gem5.opt --debug-flags=Exec run-se.py ~/gem5-tests/matmul.x86 --options "4" | head -n 40
```

<details><summary>What a trace line contains</summary>
<pre><code>&lt;tick&gt;: &lt;cpu&gt; : &lt;address&gt; : &lt;instruction&gt; : &lt;operation class&gt; : D=&lt;result&gt; A=&lt;memory address&gt;</code></pre>
<p>Each line shows the time (in ticks), the CPU, the instruction address, the instruction itself, its type
(for example <code>IntAlu</code>, <code>MemRead</code>, <code>MemWrite</code>), its result and, for memory
instructions, the address accessed. The exact format varies between gem5 versions.</p>
</details>

Traces get very large. Write them to a file instead, compressed if the name ends in `.gz`:

```bash
./build/ALL/gem5.opt --debug-flags=Exec --debug-file=trace.out.gz \
    run-se.py ~/gem5-tests/matmul.x86 --options "16"
```

The file is saved in `m5out/`. To see all available debug flags:

```bash
./build/ALL/gem5.opt --debug-help
```

### Statistics

After every run, `m5out/stats.txt` contains the statistics collected during the simulation:

```bash
head -n 20 m5out/stats.txt
```

<details><summary>Show the first lines of stats.txt</summary>
<pre><code>---------- Begin Simulation Statistics ----------
simSeconds        ...   # Number of seconds simulated (Second)
simTicks          ...   # Number of ticks simulated (Tick)
finalTick         ...   # Number of ticks from beginning of simulation
simFreq           ...   # The number of ticks per simulated second ((Tick/Second))
hostSeconds       ...   # Real time elapsed on the host (Second)
simInsts          ...   # Number of instructions simulated (Count)
...</code></pre>
</details>

Useful entries to start with: `simSeconds` (simulated time), `simInsts` (instructions executed), and the cache
statistics (search for `l1d`, `l1i`, `l2` and `miss`). `m5out/config.ini` records the exact machine that was
simulated.

## 9. What changed since the 2013 tutorial {#changes}

| 2013 tutorial | Current gem5 |
|---|---|
| `hg clone http://repo.gem5.org/gem5` (Mercurial) | `git clone https://github.com/gem5/gem5` |
| Python 2, SWIG | Python 3.10 or newer; SWIG is no longer needed |
| `build/ARM/gem5.opt`, `build/X86/gem5.opt` | `build/ALL/gem5.opt` covers every ISA |
| ALPHA ISA | Removed from gem5 |
| `configs/example/se.py`, `fs.py` | Deprecated; use the gem5 standard library |
| Code Sourcery Arm cross-compiler | `gcc-aarch64-linux-gnu` from the Linux distribution |
| m5threads library for pthreads | Archived (2023); use `-static -pthread` and enough cores |
| Disk images in `/opt/full_system_images` | Downloaded automatically from gem5 Resources |
| `--trace-file=` | `--debug-file=` |
| stats named `sim_seconds`, `sim_insts` | Renamed to `simSeconds`, `simInsts` |

## 10. Downloads {#files}

**Files for this tutorial**

- [matmul.c]({{ files }}matmul.c): single-threaded matrix multiplication
- [matmul_pthread.c]({{ files }}matmul_pthread.c): multithreaded version (pthreads)
- [run-se.py]({{ files }}run-se.py): gem5 script to run your own programs in SE mode

**Original LaCASA tutorials (2013–2014, archived)**

These are the original plain-text tutorials by Aleksandar Milenković. They were written for gem5 in 2013 and the
LaCASA lab machines at the time; many commands no longer work with current gem5.

- [Getting Started with gem5 (2013)]({{ files }}GettingStarted_Gem5_2013.txt)
- [Running Programs on gem5 (2013)]({{ files }}RunningPrograms_Gem5_2013.txt)
- [Getting Started with m5threads (2014)]({{ files }}GettingStarted_m5threads_2014.txt)

**Further reading:** [gem5 documentation](https://www.gem5.org/documentation/) ·
[Learning gem5](https://www.gem5.org/documentation/learning_gem5/introduction/) ·
[gem5 Resources](https://resources.gem5.org/)

</div>
</div>
</div>
