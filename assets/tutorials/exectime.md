---
layout: page
title: "Measuring Program Execution Time"
subtitle: "From the date command to clock() and gettimeofday():<br>timing your programs on Linux"
permalink: /tutorials/exectime/
---

{% assign folder = '/assets/exectime/' | relative_url %}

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
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Beginner</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> About 1 hour</div></div>
    <div class="column"><div class="info-box"><strong>Platform:</strong> Linux lab server</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p>How long does your program, or one loop inside it, really take? This tutorial compares the ways to measure execution time on Linux, from the <code>date</code> and <code>time</code> commands to the <code>clock()</code> and <code>gettimeofday()</code> functions, and shows how to sanity-check a measurement by estimating it from clock cycles.</p>

        <p><strong>Author:</strong> Dr. Aleksandar Milenković<br><strong>Version:</strong> 0.5 (Fall 2020)<br><strong>Used in:</strong> CPE 631 and CPE 619</p>

        <h4>Document</h4>
        <ul class="doc-list">
          <li class="on">
            <a class="doc-name" href="{{ folder }}Execution_Time_Measurements_blackhawk.pdf#view=FitH&navpanes=0" target="docviewer">blackhawk.ece.uah.edu</a>
            <span class="doc-tag">v0.5 · 2020</span>
            <a class="doc-dl" href="{{ folder }}Execution_Time_Measurements_blackhawk.pdf" download title="Download PDF">⬇</a>
          </li>
        </ul>

        <h4>What you'll learn</h4>
        <ul>
          <li>Why <code>date</code> is too coarse for short programs</li>
          <li>Reading <code>real</code>, <code>user</code> and <code>sys</code> from <code>time</code></li>
          <li>Timing a code section with <code>clock()</code>, including its overhead</li>
          <li>Estimating execution time from instructions and clock cycles</li>
          <li>Timing long runs with <code>gettimeofday()</code></li>
        </ul>

        <h4>Before you start</h4>
        <ul>
          <li>An account on the lab server (blackhawk)</li>
          <li>Basic Linux command line and C</li>
        </ul>

        <p class="mt-4">Next steps: <a href="{{ '/tutorials/papi/' | relative_url }}">Getting Started with PAPI</a> · <a href="{{ '/tutorials/perf/' | relative_url }}">Profiling with Linux perf</a></p>
      </div>
    </div>

    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe name="docviewer" src="{{ folder }}Execution_Time_Measurements_blackhawk.pdf#view=FitH&navpanes=0"
              title="Measuring program execution time (PDF)"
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
