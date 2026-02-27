import os
import numpy as np
import pandas as pd
from scipy.signal import butter, filtfilt

DATA_DIR = "Data"
OUT_FILE = "Dataset/breathing_dataset.csv"

FS = 32
WINDOW = 30
STRIDE = 15

# Filter function for handling noise in the signals. You can adjust the low and high cutoff frequencies as needed.
def bandpass(signal, fs, low=0.17, high=0.4, order=4):
    nyq = 0.5 * fs
    b, a = butter(order, [low/nyq, high/nyq], btype='band')
    return filtfilt(b, a, signal)


# get label for a given window based on the events. If an event overlaps with the window for more than 15 seconds, we assign that event's label to the window. Otherwise, we label it as "Normal".
def get_label(win_start, win_end, events):

    for _, ev in events.iterrows():

        overlap_start = max(win_start, ev["start"])
        overlap_end   = min(win_end, ev["end"])

        overlap = (overlap_end - overlap_start).total_seconds()

        if overlap > 15:
            return ev["event"]

    return "Normal"

# Loaders for each signal type. They read the respective text files, extract the time and value pairs, and return a DataFrame with time as the index and the signal values as a column.
def process_files_to_df(file_path,name):
  with open(file_path, "r") as f:
    lines = f.readlines()

  data_start=None
  for i, line in enumerate(lines):
    if line.strip() == "Data:":
      data_start = i+1
      break

  data = lines[data_start:]
  time = []
  values = []
  for row in data:
    if ";" in row:
      t,v=row.strip().split(";")
      time.append(t.strip())
      values.append(float(v.strip()))

  df = pd.DataFrame({
    "time":time,
    f"{name}":values
  })

  df['time']=pd.to_datetime(df['time'], format="%d.%m.%Y %H:%M:%S,%f")

  df.set_index("time", inplace=True)
  return df

def load_events(file_path):
    with open(file_path, "r") as f:
        lines = f.readlines()

    rows=[line.strip() for line in lines if ";" in line]

    start_times=[]
    end_times=[]
    labels=[]

    for row in rows:
        data=row.split(';')
        time_range=data[0]
        label=data[2].strip()

        start_time,end_time=time_range.split('-')

        start=pd.to_datetime(start_time, format="%d.%m.%Y %H:%M:%S,%f")
        end=pd.to_datetime(f"30.05.2024 {end_time}",format="%d.%m.%Y %H:%M:%S,%f")

        if end < start:
            end += pd.Timedelta(days=1)

        start_times.append(start)
        end_times.append(end)
        labels.append(label)

    events = pd.DataFrame({
        "start": start_times,
        "end": end_times,
        "event": labels
    })

    return events

# Helper function to find file by pattern
def find_file(folder, pattern, exclude=None):
    """Find first file in folder that contains the pattern"""
    files = os.listdir(folder)
    for f in files:
        if pattern.lower() in f.lower():
            if exclude and exclude.lower() in f.lower():
                continue
            return os.path.join(folder, f)
    raise FileNotFoundError(f"No file matching '{pattern}' found in {folder}")

# main loop to create the dataset
dataset = []

participants = [p for p in os.listdir(DATA_DIR) if os.path.isdir(os.path.join(DATA_DIR, p)) and p.startswith("AP")]

for pid in participants:

    print(f"Processing {pid}")

    folder = os.path.join(DATA_DIR, pid)

    try:
        # 🔹 load your already-built loaders here - find files dynamically
        flow = process_files_to_df(find_file(folder, "flow", exclude="events"), "flow")
        thor = process_files_to_df(find_file(folder, "thorac"), "thorac")
        spo2 = process_files_to_df(find_file(folder, "spo2"), "spo2")

        events = load_events(find_file(folder, "flow events"))
    except Exception as e:
        print(f"  ⚠️ Skipping {pid}: {e}")
        continue

    # 🔹 merge & fill
    df = flow.join(thor).join(spo2)
    df["spo2"] = df["spo2"].ffill()

    # 🔹 filtering
    df["flow_f"] = bandpass(df["flow"], FS)
    df["thor_f"] = bandpass(df["thorac"], FS)

    # 🔹 windowing
    start = df.index.min()
    end   = df.index.max()

    current = start

    while current + pd.Timedelta(seconds=WINDOW) <= end:

        segment = df.loc[current: current + pd.Timedelta(seconds=WINDOW)]

        label = get_label(current, segment.index[-1], events)

        dataset.append({
            "participant": pid,
            "label": label,
            "flow": segment["flow_f"].values,
            "thorac": segment["thor_f"].values,
            "spo2": segment["spo2"].values
        })

        current += pd.Timedelta(seconds=STRIDE)


# 🔹 SAVE
pd.DataFrame(dataset).to_csv(OUT_FILE)

print("Dataset created ✅")