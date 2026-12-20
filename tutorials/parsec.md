---
layout: page
title: Getting Started with PARSEC 3.0
subtitle: "Build and run the PARSEC multithreaded<br>benchmark suite on the lab machines"
permalink: /tutorials/parsec/
---

{% assign pdf = '/assets/parsec/Running_Parsec-3.0.pdf' | relative_url %}

<style>
  .wide { position: relative; width: 96vw; left: 50%; margin-left: -48vw; }
  .info-box { background: #178dab; color: #fff; border-radius: 8px; padding: 1rem;
              text-align: center; font-size: 1.15rem; }
  .info-box strong { color: #fff; }
  .side h4 { margin-top: 1.25rem; margin-bottom: .4rem; }
  .side ol, .side ul { margin-top: 0; }
  .tags { display: flex; flex-wrap: wrap; gap: .3rem; }
  .tags span { font-size: .8rem; padding: .1rem .5rem; border-radius: 5px; background: #e3f4f8; color: #0f6f87; }
</style>

<div class="wide">

  <div class="columns mb-4">
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Beginner</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 1–2 hours</div></div>
    <div class="column"><div class="info-box"><strong>Platform:</strong> Linux lab machine</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p>PARSEC (Princeton Application Repository for Shared-Memory Computers) is a suite of multithreaded
        benchmark programs for research on chip multiprocessors. This guide shows where PARSEC 3.0 is installed
        in the lab, how to build it with <code>parsecmgmt</code>, and the exact command line for running each
        benchmark directly, for example on an architectural simulator.</p>

        <p><strong>Authors:</strong> Dr. Aleksandar Milenković, with Mounika Ponugoti<br>
        <strong>Version:</strong> 1.0 (Spring 2016)</p>

        <p><a class="button is-primary is-fullwidth" href="{{ pdf }}" download>Download the PDF</a></p>

        <h4>What you'll learn</h4>
        <ul>
          <li>How the PARSEC distribution is organized</li>
          <li>The workloads and the six input sizes (test to native)</li>
          <li>Setting up your environment with <code>env.sh</code></li>
          <li>Building all benchmarks with <code>parsecmgmt</code></li>
          <li>Running each benchmark directly from the command line</li>
        </ul>

        <h4>Workloads covered</h4>
        <div class="tags">
          <span>blackscholes</span><span>bodytrack</span><span>canneal</span><span>dedup</span>
          <span>facesim</span><span>ferret</span><span>fluidanimate</span><span>freqmine</span>
          <span>raytrace</span><span>streamcluster</span><span>swaptions</span><span>vips</span><span>x264</span>
        </div>

        <h4>Before you start</h4>
        <ul>
          <li>An account on the lab machine (eb136i-t1600)</li>
          <li>Basic Linux command line</li>
        </ul>

        <p class="mt-4">More: <a href="https://parsec.cs.princeton.edu/">PARSEC benchmark suite</a></p>
      </div>
    </div>

    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe src="{{ pdf }}#view=FitH&navpanes=0"
              title="PARSEC 3.0 tutorial (PDF)"
              style="width: 100%; flex: 1; min-height: 80vh; border: 1px solid #ddd; border-radius: 6px;"></iframe>
      <p class="is-size-7 mt-2">If the PDF does not show (common on phones), use the download button.</p>
    </div>

  </div>
</div>
