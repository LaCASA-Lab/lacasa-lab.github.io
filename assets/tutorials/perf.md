---
layout: page
title: "Profiling with Linux perf"
subtitle: "Count hardware events, sample hot spots,<br>and see where your program spends its time"
permalink: /tutorials/perf/
---

{% assign folder = '/assets/perf/' | relative_url %}

<style>
  .wide { position: relative; width: 96vw; left: 50%; margin-left: -48vw; }
  .info-box { background: #178dab; color: #fff; border-radius: 8px; padding: 1rem;
              text-align: center; font-size: 1.15rem; }
  .info-box strong { color: #fff; }
  .side h4 { margin-top: 1.25rem; margin-bottom: .4rem; }
  .side ol, .side ul { margin-top: 0; }
  .doc-list { list-style: none; margin: 0 !important; padding: 0; }
  .doc-list li { display: flex; align-items: center; gap: .6rem; padding: .5rem;
                 border-bottom: 1px solid #eee; margin: 0 !important; border-radius: 6px; }
  .doc-list li.on { background: #e3f4f8; border-bottom-color: transparent; }
  .doc-name { flex: 1; color: #333; }
  .doc-list li.on .doc-name { color: #0f6f87; font-weight: 600; }
  .doc-tag { font-size: .75rem; padding: .05rem .45rem; border-radius: 5px; background: #178dab; color: #fff; white-space: nowrap; }
  .doc-dl { font-size: .85rem; color: #888; }
  .doc-dl:hover { color: #178dab; }
  .warn { background: #fff6e0; border-left: 4px solid #e0a100; padding: .7rem .9rem; margin: 1rem 0; border-radius: 0; font-size: .9rem; }
</style>

<div class="wide">

  <div class="columns mb-4">
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Intermediate</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 1–2 hours</div></div>
    <div class="column"><div class="info-box"><strong>Platform:</strong> Linux lab server</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p><code>perf</code> is the standard Linux tool for performance analysis. It reads the processor's hardware counters and the kernel's software counters through one simple command line. This tutorial covers counting events with <code>perf stat</code> and finding hot spots with <code>perf record</code>, <code>perf report</code> and <code>perf annotate</code>.</p>

        <p><strong>Author:</strong> Dr. Aleksandar Milenković<br><strong>Version:</strong> 0.3 (Spring 2021)<br><strong>Used in:</strong> CPE 631 and CPE 619</p>

        <h4>Document</h4>
        <ul class="doc-list">
          <li class="on">
            <a class="doc-name" href="{{ folder }}Perf_Tool_blackhawk.pdf#view=FitH&navpanes=0" target="docviewer">blackhawk.ece.uah.edu</a>
            <span class="doc-tag">v0.3 · 2021</span>
            <a class="doc-dl" href="{{ folder }}Perf_Tool_blackhawk.pdf" download title="Download PDF">⬇</a>
          </li>
        </ul>

        <h4>What you'll learn</h4>
        <ul>
          <li>The main <code>perf</code> commands and how to get help on them</li>
          <li>Hardware, software and cache events (<code>perf list</code>)</li>
          <li>Counting events with <code>perf stat</code>, including repeated runs</li>
          <li>Sampling a program with <code>perf record</code></li>
          <li>Reading the profile with <code>perf report</code> and <code>perf annotate</code></li>
        </ul>

        <h4>Before you start</h4>
        <ul>
          <li>An account on the lab server (blackhawk)</li>
          <li>Basic Linux command line and C</li>
          <li>Recommended: <a href="{{ '/tutorials/exectime/' | relative_url }}">Measuring Program Execution Time</a> first (it uses the same example program)</li>
        </ul>

        <p class="mt-4">More: <a href="https://man7.org/linux/man-pages/man1/perf.1.html">perf manual page</a></p>
      </div>
    </div>

    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe name="docviewer" src="{{ folder }}Perf_Tool_blackhawk.pdf#view=FitH&navpanes=0"
              title="Linux perf tutorial (PDF)"
              style="width: 100%; flex: 1; min-height: 80vh; border: 1px solid #ddd; border-radius: 6px;"></iframe>
      <p class="is-size-7 mt-2">If the PDF does not show (common on phones), use the ⬇ download link.</p>
    </div>

  </div>
</div>

<script>
  document.querySelectorAll('.doc-name').forEach(function (link) {
    link.addEventListener('click', function () {
      document.querySelectorAll('.doc-list li').forEach(function (li) { li.classList.remove('on'); });
      link.parentElement.classList.add('on');
    });
  });
</script>
