---
layout: page
title: Tutorials
subtitle: Guides and how-tos from the lab
permalink: /tutorials/
---

<style>
  .course-card { height: 100%; display: flex; flex-direction: column; border-radius: 10px; overflow: hidden; }
  .course-card .card-image img { width: 100%; aspect-ratio: 9 / 5; object-fit: cover; display: block; }
  .course-card .card-text-image { width: 100%; aspect-ratio: 9 / 5; background: #178dab; color: #fff;
                                  display: flex; flex-direction: column; align-items: center; justify-content: center;
                                  font-size: 2rem; font-weight: 600; }
  .course-card .card-text-image span { font-size: 1rem; font-weight: 400; opacity: .85; }
  .course-card .card-content { flex: 1; }
  .course-card .course-name { font-size: 1.3rem; font-weight: 600; margin-bottom: .35rem; }
  .course-card .buttons { margin-top: .75rem; }
  .course-btn { background: #178dab !important; color: #fff !important; border: none !important; }
  .course-placeholder { height: 100%; min-height: 320px; border: 2px dashed #cfd8dc; border-radius: 10px;
                        display: flex; align-items: center; justify-content: center; color: #9aa5ab;
                        font-size: 1.1rem; }
</style>

<div class="columns is-multiline">

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/kicad-card.jpg' | relative_url }}" alt="Finished 555-timer LED flasher PCB">
      </div>
      <div class="card-content">
        <p class="course-name">Designing Your First PCB Using KiCad</p>
        <p>Build a 555-timer LED flasher on a breadboard, then design, order, and solder your own two-layer PCB.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/kicad-pcb/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/intel-vtune-card.jpg' | relative_url }}" alt="Example hotspots chart showing CPU time per function">
      </div>
      <div class="card-content">
        <p class="course-name">Intel VTune Tutorial</p>
        <p>Find performance bottlenecks in your programs with the Intel VTune Profiler.</p>
        <div class="buttons">
          <a class="button course-btn" href="https://github.com/uah-lacasa/vtune_tutorial">View on GitHub</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/gem5-card.jpg' | relative_url }}" alt="Terminal running a gem5 simulation">
      </div>
      <div class="card-content">
        <p class="course-name">Getting Started with gem5</p>
        <p>Build the gem5 simulator, run your own programs in it, and read the traces and statistics it produces.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/gem5/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/papi-card.jpg' | relative_url }}" alt="Terminal showing PAPI instruction and cycle counts">
      </div>
      <div class="card-content">
        <p class="course-name">Getting Started with PAPI</p>
        <p>Use hardware performance counters to measure instructions, cycles, CPI and cache misses in your programs.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/papi/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/parsec-card.jpg' | relative_url }}" alt="Terminal building and running PARSEC benchmarks">
      </div>
      <div class="card-content">
        <p class="course-name">Getting Started with PARSEC 3.0</p>
        <p>Build and run the PARSEC multithreaded benchmarks, with the command line for every workload and input size.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/parsec/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/exectime-card.jpg' | relative_url }}" alt="Stopwatch next to the output of the time command">
      </div>
      <div class="card-content">
        <p class="course-name">Measuring Program Execution Time</p>
        <p>Compare date, time, clock() and gettimeofday() for timing programs and code sections on Linux.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/exectime/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/perf-card.jpg' | relative_url }}" alt="Profile bars showing where a program spends its time">
      </div>
      <div class="card-content">
        <p class="course-name">Profiling with Linux perf</p>
        <p>Count hardware events with perf stat and find your program's hot spots with perf record and report.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/perf/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/spec-card.jpg' | relative_url }}" alt="Gauge and benchmark score bars">
      </div>
      <div class="card-content">
        <p class="course-name">SPEC CPU Benchmarks</p>
        <p>Build and run the SPEC CPU2017 and CPU2006 suites, with the command line for every benchmark.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/spec/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/xen-card.jpg' | relative_url }}" alt="Diagram of virtual machines on a hypervisor on an ARM board">
      </div>
      <div class="card-content">
        <p class="course-name">Xen Hypervisor on the Odroid XU4</p>
        <p>Build and boot the Xen hypervisor on an ARM board, then launch your own virtual machine.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/xen/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/static-analysis-card.jpg' | relative_url }}" alt="Hex dump of an executable header under a magnifying glass">
      </div>
      <div class="card-content">
        <p class="course-name">Static Analysis of Windows Executables</p>
        <p>Free tools for looking inside an .exe or .dll without running it: hashes, strings, packers, PE headers and DLLs.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/static-analysis/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="course-placeholder">More tutorials coming soon</div>
  </div>

</div>
