---
layout: page
title: Getting Started with PAPI
subtitle: "Count instructions, cycles and cache misses<br>with your processor's hardware counters"
permalink: /tutorials/papi/
---

{% assign folder = '/assets/papi/' | relative_url %}

<style>
  .wide { position: relative; width: 96vw; left: 50%; margin-left: -48vw; }
  .info-box { background: #178dab; color: #fff; border-radius: 8px; padding: 1rem;
              text-align: center; font-size: 1.15rem; }
  .info-box strong { color: #fff; }
  .side h4 { margin-top: 1.25rem; margin-bottom: .4rem; }
  .side ol, .side ul { margin-top: 0; }
  .machine-list { list-style: none; margin: 0 !important; padding: 0; }
  .machine-list li { display: flex; align-items: center; gap: .6rem; padding: .5rem;
                     border-bottom: 1px solid #eee; margin: 0 !important; border-radius: 6px; }
  .machine-list li.on { background: #e3f4f8; border-bottom-color: transparent; }
  .machine-name { flex: 1; color: #333; }
  .machine-list li.on .machine-name { color: #0f6f87; font-weight: 600; }
  .machine-tag { font-size: .75rem; padding: .05rem .45rem; border-radius: 5px; background: #178dab; color: #fff; }
  .machine-dl { font-size: .85rem; color: #888; }
  .machine-dl:hover { color: #178dab; }
</style>

<div class="wide">

  <div class="columns mb-4">
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Intermediate</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 1–2 hours</div></div>
    <div class="column"><div class="info-box"><strong>Platform:</strong> Linux lab servers</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p>PAPI (Performance Application Programming Interface) gives programs access to the hardware
        performance counters built into modern processors. This tutorial shows how to set up PAPI on the lab
        servers, explore the available events, and measure instructions, cycles and CPI in your own serial
        and OpenMP programs.</p>

        <p><strong>Author:</strong> Dr. Aleksandar Milenković<br>
        <strong>Used in:</strong> CPE 631 and CPE 619</p>

        <h4>Choose your server</h4>
        <ul class="machine-list">
          <li class="on">
            <a class="machine-name" href="{{ folder }}PAPI_gauss.pdf#view=FitH&navpanes=0" target="papiviewer">gauss.ece.uah.edu</a>
            <span class="machine-tag">v10 · 2022</span>
            <a class="machine-dl" href="{{ folder }}PAPI_gauss.pdf" download title="Download PDF">⬇</a>
          </li>
          <li>
            <a class="machine-name" href="{{ folder }}PAPI_blackhawk.pdf#view=FitH&navpanes=0" target="papiviewer">blackhawk.ece.uah.edu</a>
            <span class="machine-tag">v9 · 2021</span>
            <a class="machine-dl" href="{{ folder }}PAPI_blackhawk.pdf" download title="Download PDF">⬇</a>
          </li>
        </ul>
        <p class="is-size-7 mt-1">Both versions use PAPI 6.0.0.1. They differ only in the server-specific paths and setup.</p>

        <h4>What you'll learn</h4>
        <ul>
          <li>Set up your account to use PAPI</li>
          <li>List the available events with <code>papi_avail</code> and <code>papi_native_avail</code></li>
          <li>Run PAPI's built-in test programs</li>
          <li>Instrument a C program to count instructions and cycles</li>
          <li>Calculate CPI and compare it with measured time</li>
          <li>Measure a parallel OpenMP program (DAXPY)</li>
        </ul>

        <h4>Before you start</h4>
        <ul>
          <li>An account on one of the lab servers</li>
          <li>Basic Linux command line, C, and <code>make</code></li>
        </ul>

        <p class="mt-4">More: <a href="https://icl.utk.edu/papi/">PAPI project at the University of Tennessee</a></p>
      </div>
    </div>

    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe name="papiviewer" src="{{ folder }}PAPI_gauss.pdf#view=FitH&navpanes=0"
              title="PAPI tutorial (PDF)"
              style="width: 100%; flex: 1; min-height: 80vh; border: 1px solid #ddd; border-radius: 6px;"></iframe>
      <p class="is-size-7 mt-2">If the PDF does not show (common on phones), use the ⬇ download links.</p>
    </div>

  </div>
</div>

<script>
  document.querySelectorAll('.machine-name').forEach(function (link) {
    link.addEventListener('click', function () {
      document.querySelectorAll('.machine-list li').forEach(function (li) { li.classList.remove('on'); });
      link.parentElement.classList.add('on');
    });
  });
</script>
