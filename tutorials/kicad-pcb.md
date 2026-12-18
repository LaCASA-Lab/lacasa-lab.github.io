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
  .info-box { background: #178dab; color: #fff; border-radius: 8px; padding: 1rem;
              text-align: center; font-size: 1.15rem; }
  .info-box strong { color: #fff; }
  .side h4 { margin-top: 1.25rem; margin-bottom: .4rem; }
  .side ol, .side ul { margin-top: 0; }
</style>

<div class="wide">

  <div class="columns mb-4">
    <div class="column"><div class="info-box"><strong>Difficulty:</strong> Easy</div></div>
    <div class="column"><div class="info-box"><strong>Time required:</strong> 4–8 hours</div></div>
    <div class="column"><div class="info-box"><strong>Level:</strong> Beginner, no KiCad experience needed</div></div>
  </div>

  <div class="columns">

    <div class="column is-4">
      <div class="side">
        <p>Build a 555-timer LED flasher on a breadboard, then turn it into a real, manufactured
        two-layer PCB that you solder and test yourself.</p>

        <p><strong>Authors:</strong> Dr. Aleksandar Milenković and Vojin Dzeletović<br>
        <strong>Version:</strong> 1.1</p>

        <p><a class="button is-primary is-fullwidth" href="{{ pdf }}" download>Download the PDF</a></p>

        <h4>Learning objectives</h4>
        <p>After completing this tutorial, you should be able to:</p>
        <ol>
          <li>Explain the basic construction and purpose of a two-layer PCB.</li>
          <li>Explain the operation of a 555 timer in astable mode.</li>
          <li>Calculate the approximate frequency, period, and duty cycle of a 555 oscillator.</li>
          <li>Construct and test the circuit on a solderless breadboard.</li>
          <li>Create and organize a KiCad project.</li>
          <li>Draw a schematic and run the Electrical Rules Checker.</li>
          <li>Distinguish between schematic symbols and PCB footprints.</li>
          <li>Select footprints that match actual physical components.</li>
          <li>Place and route a two-layer through-hole PCB.</li>
          <li>Add a board outline, ground plane, and silkscreen labels.</li>
          <li>Run the Design Rules Checker and inspect the board in the 3D Viewer.</li>
          <li>Generate and inspect Gerber and drill files.</li>
          <li>Order a prototype PCB.</li>
          <li>Assemble and hand-solder through-hole components safely.</li>
        </ol>

        <h4>Prerequisites</h4>
        <p>This tutorial assumes that you:</p>
        <ul>
          <li>Understand voltage, current, resistance, and capacitance.</li>
          <li>Can apply Ohm's law.</li>
          <li>Can identify resistor and capacitor values.</li>
          <li>Have basic experience using a breadboard and digital multimeter.</li>
          <li>Understand the distinction between V<sub>CC</sub> and ground.</li>
          <li>Have access to a Windows computer on which software can be installed.</li>
        </ul>
        <p>Prior experience with KiCad or PCB fabrication is not required.</p>
      </div>
    </div>
    
    <div class="column is-8" style="display: flex; flex-direction: column;">
      <iframe src="{{ pdf }}#view=FitH&navpanes=0"
              title="KiCad PCB tutorial (PDF)"
              style="width: 100%; flex: 1; min-height: 80vh; border: 1px solid #ddd; border-radius: 6px;"></iframe>
      <p class="is-size-7 mt-2">If the PDF does not show (common on phones), use the download button.</p>
    </div>

  </div>
</div>
