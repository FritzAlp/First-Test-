print("hello")
import numpy as np
print(np.array([1, 2, 3]))
import pandas as pd
import json

# CSV-Datensatz einlesen
data = pd.read_csv("indoor_temperature_humidity.csv")

# Metadata-Datei einlesen
with open("metadata.json", "r") as file:
    metadata = json.load(file)

# Erste Zeilen anzeigen
print("Dataset preview:")
print(data.head())

print("\nMetadata:")
print(metadata["dataset_name"])
print(metadata["description"])
import pandas as pd
import json

data = pd.read_csv("indoor_temperature_humidity.csv")

with open("metadata.json", "r") as file:
    metadata = json.load(file)

print("Dataset name:")
print(metadata["dataset_name"])

print("\nDataset preview:")
print(data.head())

print("\nBasic statistics:")
print(data.describe())

print("\nAverage temperature:")
print(data["temperature_celsius"].mean())

print("\nAverage humidity:")
print(data["humidity_percent"].mean())
