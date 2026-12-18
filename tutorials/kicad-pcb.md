---
layout: page
title: Designing Your First PCB Using KiCad
subtitle: From breadboard blinks to a board of your own
permalink: /tutorials/kicad-pcb/
hero_image: /lacasa-website/assets/kicad/kicad-pcb-banner.jpg
---

{% assign pdf = '/assets/kicad/KiCAD_LaCASA_Tutorial_v1.1.pdf' | relative_url %}

<style>
  .wide { position: relative; width: 96vw; left: 50%; margin-left: -48vw; }
  .info-box { background: #0f7f99; color: #fff; border-radius: 8px; padding: 1rem;
              text-align: center; font-size: 1.15rem; }
  .info-box strong { color: #fff; }
  .side { position: sticky; top: 1rem; }
  .side h4 { margin-top: 1.25rem; margin-bottom: .4rem; }
  .side ul { margin-top: 0; }
</style>

<div class="wide">

  <div class="columns mb-4">
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Easy</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 4–8 hours</div></div>
    <div class="column"><div class="info-box"><strong>Level:</strong> Beginner, no KiCad experience needed</div></div>
  </div>

  <div class="columns">

    <div class="column is-3">
      <div class="side">
        <p>Build a 555-timer LED flasher on a breadboard, then turn it into a real, manufactured
        two-layer PCB that you solder and test yourself.</p>

        <p><strong>Authors:</strong> Dr. Aleksandar Milenković and Vojin Dzeletović<br>
        <strong>Version:</strong> 1.1</p>

        <p><a class="button is-primary is-fullwidth" href="{{ pdf }}" download>Download the PDF</a></p>

        <h4>What you'll learn</h4>
        <ul>
          <li>How a two-layer PCB is built</li>
          <li>How a 555 timer works in astable mode</li>
          <li>Building and testing the circuit on a breadboard</li>
          <li>Drawing a schematic in KiCad and running ERC</li>
          <li>Choosing footprints that match real parts</li>
          <li>Placing and routing a two-layer board</li>
          <li>Running DRC and checking the 3D view</li>
          <li>Generating Gerber and drill files</li>
          <li>Ordering the PCB and soldering it</li>
        </ul>

        <h4>Before you start</h4>
        <ul>
          <li>Basic circuits: Ohm's law, resistors, capacitors</li>
          <li>Some breadboard and multimeter experience</li>
          <li>A Windows computer to install KiCad</li>
        </ul>
      </div>
    </div>

    <div class="column is-9">
      <iframe src="{{ pdf }}#view=FitH&navpanes=0"
              title="KiCad PCB tutorial (PDF)"
              style="width: 100%; height: 85vh; border: 1px solid #ddd; border-radius: 6px;"></iframe>
      <p class="is-size-7 mt-2">If the PDF does not show (common on phones), use the download button.</p>
    </div>

  </div>
</div>
