---
layout: page
title: "Xen Hypervisor on the Odroid XU4"
subtitle: "Build a Xen-enabled system, boot dom0,<br>and launch a virtual machine on an ARM board"
permalink: /tutorials/xen/
---

{% assign folder = '/assets/xen/' | relative_url %}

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
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Advanced</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 4–6 hours</div></div>
    <div class="column"><div class="info-box"><strong>Hardware:</strong> Odroid XU4 + Linux PC</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p>A step-by-step guide to running the Xen hypervisor on the Odroid XU4 ARM board: preparing the SD card and a virtualization-ready bootloader, building Xen and the dom0 kernel, configuring the Xen tools and networking, and creating and launching a guest virtual machine (domU).</p>

        <p><strong>Authors:</strong> Ryan Cowart, with Armen Dzhagaryan and Dr. Aleksandar Milenković</p>

        <div class="warn"><strong>Archived guide.</strong> Written around 2015 for Ubuntu 14.04. Some download links and package versions have since changed.</div>

        <h4>Document</h4>
        <ul class="doc-list">
          <li class="on">
            <a class="doc-name" href="{{ folder }}Xen_Odroid_XU4_Setup.pdf#view=FitH&navpanes=0" target="docviewer">Xen on Odroid XU4</a>
            <span class="doc-tag">Setup guide</span>
            <a class="doc-dl" href="{{ folder }}Xen_Odroid_XU4_Setup.pdf" download title="Download PDF">⬇</a>
          </li>
        </ul>

        <h4>What you'll learn</h4>
        <ul>
          <li>Setting up ARM cross-compilation toolchains</li>
          <li>Flashing Ubuntu and a HYP-mode bootloader to the SD card</li>
          <li>Building the Xen hypervisor and the dom0 Linux kernel</li>
          <li>Building the Xen tools and a bridged network</li>
          <li>Building a domU kernel and disk image</li>
          <li>Launching the virtual machine with <code>xl create</code></li>
        </ul>

        <h4>Before you start</h4>
        <ul>
          <li>An Odroid XU4 (or XU3) board and a microSD card</li>
          <li>A Linux PC to build on</li>
          <li>Experience building Linux kernels</li>
        </ul>

        <p class="mt-4">More: <a href="https://xenproject.org/">Xen Project</a></p>
      </div>
    </div>

    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe name="docviewer" src="{{ folder }}Xen_Odroid_XU4_Setup.pdf#view=FitH&navpanes=0"
              title="Xen on Odroid XU4 guide (PDF)"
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
