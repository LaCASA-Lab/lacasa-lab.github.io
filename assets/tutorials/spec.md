---
layout: page
title: "SPEC CPU Benchmarks"
subtitle: "Build, run and launch the SPEC CPU2017<br>and CPU2006 benchmarks on the lab machines"
permalink: /tutorials/spec/
---

{% assign folder = '/assets/spec/' | relative_url %}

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
    <div class="column"><div class="info-box"><strong>Time required:</strong> 2–3 hours</div></div>
    <div class="column"><div class="info-box"><strong>Platform:</strong> Linux lab servers</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p>SPEC CPU is the industry-standard benchmark suite for compute-intensive performance. It stresses the processor, the memory hierarchy and the compiler. These guides show where SPEC CPU is installed in the lab, how to build and run it with SPEC's own tools, and the command line for every benchmark so you can run them directly, for example on a simulator.</p>

        <p><strong>Author:</strong> Dr. Aleksandar Milenković<br><strong>Used in:</strong> CPE 631 and CPE 619</p>

        <h4>Choose a version</h4>
        <ul class="doc-list">
          <li class="on">
            <a class="doc-name" href="{{ folder }}SPEC_CPU2017_blackhawk.pdf#view=FitH&navpanes=0" target="docviewer">SPEC CPU2017 (blackhawk)</a>
            <span class="doc-tag">v0.1 · 2018</span>
            <a class="doc-dl" href="{{ folder }}SPEC_CPU2017_blackhawk.pdf" download title="Download PDF">⬇</a>
          </li>
          <li>
            <a class="doc-name" href="{{ folder }}SPEC_CPU2006_v1.2.pdf#view=FitH&navpanes=0" target="docviewer">SPEC CPU2006 v1.2</a>
            <span class="doc-tag">v0.1 · 2012</span>
            <a class="doc-dl" href="{{ folder }}SPEC_CPU2006_v1.2.pdf" download title="Download PDF">⬇</a>
          </li>
        </ul>

        <h4>What you'll learn</h4>
        <ul>
          <li>The four SPEC CPU2017 suites: intspeed, fpspeed, intrate, fprate</li>
          <li>Setting up the environment with <code>shrc</code></li>
          <li>Building and running with <code>runcpu</code> (<code>runspec</code> in CPU2006) and config files</li>
          <li>Finding each benchmark's executables and inputs</li>
          <li>The reference command line for every benchmark</li>
        </ul>

        <h4>Before you start</h4>
        <ul>
          <li>An account on the lab server</li>
          <li>Basic Linux command line</li>
          <li>SPEC CPU is licensed software: use the lab's installation</li>
        </ul>

        <p class="mt-4">More: <a href="https://www.spec.org/cpu2017/">SPEC CPU2017</a> · <a href="https://www.spec.org/cpu2017/Docs/">documentation</a></p>
      </div>
    </div>

    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe name="docviewer" src="{{ folder }}SPEC_CPU2017_blackhawk.pdf#view=FitH&navpanes=0"
              title="SPEC CPU tutorial (PDF)"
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
