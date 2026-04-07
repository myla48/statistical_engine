# Statistical Engineering & Simulation Project

## Project Overview

This project implements a **pure Python statistical engine** from scratch without using external libraries.  
It can calculate key statistical measures and run a **Monte Carlo simulation** to demonstrate the **Law of Large Numbers (LLN)**.

The goal is to analyze raw numerical data, detect outliers, and understand the behavior of probabilities in large simulations.

---

## Features

- **Central Tendency**: Mean, Median, Mode (handles multimodal distributions)
- **Dispersion**: Variance (Population & Sample), Standard Deviation
- **Outlier Detection**: Detects data points beyond a threshold of standard deviations
- **Monte Carlo Simulation**: Simulates server crashes to show LLN
- **Robust Error Handling**: Handles empty lists and invalid data types
- **Unit Testing**: Verified with Python’s `unittest`

---

## Mathematical Logic

**Mean**: Sum of all values divided by count.

**Median**:

- Odd number of elements → middle value
- Even number → average of two middle values

**Mode**: Returns all most frequent values. If all values are unique, a descriptive message is returned.

**Variance**:

- **Population variance**: divide by `n`
- **Sample variance**: divide by `n - 1` (Bessel’s correction)

**Standard Deviation**: Square root of variance.

**Outlier Detection**: Points more than a configurable number of standard deviations from the mean.

---

## Setup Instructions

1. Clone the repository:

```bash
git clone <https://github.com/myla48/statistical_engine>
cd statistical_engine
```
