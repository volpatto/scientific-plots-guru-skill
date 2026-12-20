# How much did the pressure drop change in each filter?

![In this synthetic example, pressure drop fell by 1–10 kPa in seven filters after cleaning. In F04 it rose from 21 to 24 kPa.](paired.png)

**Caption.** Pressure drop across eight fictional filters before and after cleaning. Both readings assume a water flow rate of 2.0 L/min at 20 °C. Each row connects the two readings for one filter (left) and shows the difference, after minus before (right). The rows run from the largest decrease to the only increase. Each grid interval represents 6 kPa in both panels.

The synthetic data in [paired.py](paired.py) illustrate why pairing matters. The median of the eight changes is −4.5 kPa, the midpoint of −5 and −4. Subtracting the group medians gives 22.5 − 26.5 = −4.0 kPa. That calculation ignores which two readings belong to each filter. These illustrative data cannot establish whether cleaning affects pressure drop.

## Reproduce the figure

Run these commands from the repository root in a virtual environment with Python 3.12.

```sh
python -m pip install matplotlib==3.11.2
python examples/paired.py
```

The script checks each change against its filter ID and verifies the median before writing `examples/paired.png` (1800 × 1050 px). The synthetic values are fixed.

**AI disclosure.** OpenAI Codex (GPT-6) generated the illustrative data, the Matplotlib script and this explanation. Matplotlib rendered the figure.
