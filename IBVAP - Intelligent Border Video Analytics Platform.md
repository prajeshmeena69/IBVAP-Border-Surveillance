# Intelligent Border Video Analytics Platform (IBVAP) – 26187
**Problem ID:** P074 | **Category:** SIH (Faculty Research) | **Department:** CSE (AIML)

## Overview
A software-based AI surveillance prototype that transforms conventional IP-CCTV streams into an intelligent border monitoring system without specialized hardware.

## Base Research Paper
- **Title:** *BoT-SORT: Robust Associations Multi-Pedestrian Tracking* (arXiv:2206.14651)
- **Official Repository:** [NirAharon/BoT-SORT](https://github.com/NirAharon/BoT-SORT)

## Proposed Novelty Implemented
1. **Virtual-Fence Intrusion Detection:** Real-time polygon perimeter monitoring with instant breach alerts (`[INTRUDER]`).
2. **Low-Light / Night Enhancement:** LAB-space CLAHE luminance preprocessing for dark and IR CCTV footage.
3. **Conditional Sub-Module Architecture:** Designed to trigger Face Recognition and ANPR strictly upon perimeter breach to preserve real-time FPS.

## Quick Start
```bash
pip install -r requirements.txt
python run_botsort.py          # Run BoT-SORT baseline tracker
python ibvap_novelty_demo.py   # Run IBVAP virtual-fence + CLAHE prototype
