import json
from src.stat_engine import StatEngine

with open("data/sample_salaries.json") as f:
    data = json.load(f)

engine = StatEngine(data)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Standard Deviation:", engine.get_standard_deviation())
print("Outliers:", engine.get_outliers())