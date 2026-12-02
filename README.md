# Intelligent Border Video Analytics Platform (IBVAP) – 26187

**Problem ID:** P074 | **Track:** B.Tech Capstone Project (Faculty Research) | **Duration:** Semesters VI – VIII | **Department:** CSE (AIML) | **SDG Mapping:** SDG 9, SDG 16

---

## Overview
Conventional CCTV systems at border locations primarily support passive video recording and live monitoring, requiring continuous human observation. Advanced capabilities such as facial recognition, Automatic Number Plate Recognition (ANPR), virtual-fence intrusion detection, object tracking, and suspicious activity detection typically require expensive specialized hardware.

**IBVAP** is a software-based AI surveillance platform designed to transform existing IP-CCTV infrastructure into an intelligent, scalable, and cost-effective border monitoring network using Python, OpenCV, and Deep Learning.

---

## Base Research Paper & Reference Implementation
- **Paper Title:** *BoT-SORT: Robust Associations Multi-Pedestrian Tracking* (arXiv:2206.14651)
- **Authors:** Nir Aharon, Roy Orfaig, Ben-Zion Bobrovsky
- **Official Repository:** [NirAharon/BoT-SORT](https://github.com/NirAharon/BoT-SORT)
- **Why BoT-SORT:** Combines an upgraded Kalman Filter state vector with **Camera Motion Compensation (CMC)** and Re-ID appearance features—preventing target ID switches when outdoor border CCTV cameras shake due to wind or poor weather.

---

## Proposed Research Novelty (Current Prototype)
While the base paper performs general multi-object tracking across the entire frame, it lacks border-specific spatial awareness, night-time preprocessing, and compute-aware multi-task execution. Our current prototype extends BoT-SORT with:

1. **Virtual-Fence Perimeter Intrusion Engine:** Defines restricted polygon zones over live video feeds and triggers real-time visual alerts (`[INTRUDER]`) immediately upon boundary breach.
2. **Low-Light / Night-Time CCTV Enhancement:** Applies adaptive **CLAHE** (Contrast Limited Adaptive Histogram Equalization) in the LAB color space prior to inference to preserve detection accuracy in dim/night footage.
3. **Conditional Multi-Task Triggering (Planned Architecture):** Executes heavy sub-modules (Face Recognition and ANPR) **only** on cropped bounding boxes that breach a restricted perimeter—preserving real-time FPS on standard hardware.
4. **Temporal Suspicious Behavior Scoring (Planned Architecture):** Analyzes cross-frame trajectory history to flag loitering, erratic paths, and sudden speed spikes near border fences.

---

## Repository Structure
```text
IBVAP-Border-Surveillance/
├── run_botsort.py          # Baseline BoT-SORT tracking script
├── ibvap_novelty_demo.py   # Proposed novelty prototype (Virtual Fence + CLAHE + Breach Alert)
├── requirements.txt        # Python dependencies
├── .gitignore              # Excludes venv, model weights, and cache files
└── README.md               # Project documentation
