---
layout: page
title: "Tools for Static Analysis of Windows Executables"
subtitle: "Free tools for looking inside an .exe or .dll<br>without running it"
permalink: /tutorials/static-analysis/
---

<style>
  .wide { position: relative; width: 96vw; max-width: 1100px; left: 50%; transform: translateX(-50%); }
  .tool-row { display: flex; align-items: center; gap: 1rem; padding: .7rem 1rem;
              border: 1px solid #e3e3e3; border-radius: 8px; margin-bottom: .5rem; background: #fff; }
  .tool-row:hover { border-color: #178dab; }
  .tool-icon { width: 2.4rem; height: 2.4rem; flex-shrink: 0; border-radius: 8px; background: #e3f4f8;
               color: #0f6f87; font-weight: 700; font-size: .85rem; display: flex;
               align-items: center; justify-content: center; }
  .tool-name { width: 11rem; flex-shrink: 0; font-weight: 600; color: #333; }
  .tool-desc { flex: 1; color: #555; font-size: .95rem; }
  .tool-btn { background: #178dab; color: #fff !important; font-size: .85rem; padding: .35rem .8rem;
              border-radius: 6px; white-space: nowrap; }
  .tool-btn:hover { background: #0f6f87; }
  .tool-note { font-size: .8rem; color: #888; }
  .warn { background: #fff6e0; border-left: 4px solid #e0a100; padding: .7rem .9rem;
          margin: 1rem 0 1.5rem; border-radius: 0; font-size: .95rem; }
  @media (max-width: 700px) {
    .tool-row { flex-wrap: wrap; }
    .tool-name { width: auto; flex: 1; }
    .tool-desc { flex-basis: 100%; order: 3; }
  }
</style>

<div class="wide">

<p>Static analysis means examining a program without running it: its hashes, its text, how it was packed,
its headers, its resources and the DLLs it depends on. The tools below are listed roughly in the order
you would use them on an unknown executable.</p>

<div class="warn"><strong>Be careful with unknown files.</strong> Work with suspicious executables only inside
a virtual machine, and never run them. Uploading a file to VirusTotal shares it publicly with security researchers,
so don't upload private or confidential files.</div>

{% assign tools = site.data.static_analysis_tools %}
{% for t in tools %}
  <div class="tool-row">
    <div class="tool-icon">{{ t.icon }}</div>
    <div class="tool-name">{{ t.name }}{% if t.note %}<br><span class="tool-note">{{ t.note }}</span>{% endif %}</div>
    <div class="tool-desc">{{ t.desc }}</div>
    <a class="tool-btn" href="{{ t.link }}" target="_blank" rel="noopener">{{ t.button }} ↗</a>
  </div>
{% endfor %}

<p class="is-size-7 mt-4">Links checked December 2026. This list updates the lab's original "Tools for Static
Analysis of Windows Executables" page: FCIV, PEiD and PEBrowsePro have been replaced because they are no
longer available or maintained.</p>

</div>
