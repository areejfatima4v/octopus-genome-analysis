# 🐙 Octopus Genome Size Analysis

A python-based bioinformatics project comparing the estimated genome sizes of various cephalopod species, focusing on the genomic complexity of the *Octopus vulgaris* (Common Octopus) relative to other marine invertebrates.

---

## 🧬 Project Overview
Cephalopods, particularly octopuses, possess remarkably large and complex nervous systems and genomes compared to other invertebrates. This repository contains a computational analysis script that aggregates, normalizes, and compares the sequence lengths and genome sizes (in Megabases, Mb) across selected *Octopus* species and reference organisms.

### Key Objectives:
* Analyze nucleotide sequence mock lengths for genomic comparisons.
* Compare genome size variations within the *Octopodidae* family.
* Visualize or summarize genomic data variations using structured Python outputs.

---

## 🛠️ Code Architecture
The core analysis is driven by `octopus_analysis.py`. The script processes a structured dictionary of species data, calculates comparative ratios against a baseline organism, and outputs a formatted report detailing:
1. Total sequence base counts.
2. Estimated total genome size ($Mb$).
3. Percentage differences relative to standard mammalian or invertebrate models.

---

## 🚀 How to Run the Script

### Prerequisites
You only need a standard installation of Python 3.x to run this script. No external heavy libraries are required for the base analysis.

### Execution
Clone the repository and run the script from your terminal:

```bash
python octopus_analysis.py
