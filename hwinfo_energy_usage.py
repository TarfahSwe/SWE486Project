import pandas as pd
import matplotlib.pyplot as plt

# Load run times for each training run (recorded in train_eval_bert_by_size.py)
run_times = pd.read_csv("run_times.csv")  # columns: Dataset Size, Start Time, End Time

# Load HWInfo energy log
hwinfo_file = "CPU_energy_usage.CSV"
df = pd.read_csv(hwinfo_file, encoding='latin1', on_bad_lines='skip')

# Create the 'datetime' column by combining 'Date' and 'Time'
df['datetime'] = df['Date'].astype(str) + ' ' + df['Time'].astype(str)

# Convert to datetime type, skipping bad rows
df['datetime'] = pd.to_datetime(
    df['datetime'],
    format='%d.%m.%Y %H:%M:%S.%f',
    errors='coerce'
)
df = df.dropna(subset=['datetime'])  # Drop rows with bad datetime

power_col = "CPU Package Power [W]"
df[power_col] = pd.to_numeric(df[power_col], errors='coerce')
sampling_interval = 2  # seconds; adjust if you changed HWInfo interval

results = []
for _, row in run_times.iterrows():
    size = row['Dataset Size']
    start = pd.to_datetime(row['Start Time'])
    end = pd.to_datetime(row['End Time'])
    # Filter HWInfo rows within the start/end times of training
    df_filtered = df[(df['datetime'] >= start) & (df['datetime'] <= end)]
    avg_power = df_filtered[power_col].mean()
    duration_seconds = len(df_filtered) * sampling_interval
    energy_joules = avg_power * duration_seconds
    results.append({
        "Dataset Size": size,
        "Avg CPU Power (W)": f"{avg_power:.2f}",
        "Duration (s)": f"{duration_seconds:.1f}",
        "Energy (J)": f"{energy_joules:.2f}"
    })

results_df = pd.DataFrame(results)
print(results_df)
results_df.to_csv("energy_usage_by_run.csv", index=False)

# Save results table as PNG using matplotlib
fig, ax = plt.subplots(figsize=(7, 2))
ax.axis('off')
table = ax.table(cellText=results_df.values, colLabels=results_df.columns, cellLoc='center', loc='center')
table.auto_set_font_size(False)
table.set_fontsize(12)
table.auto_set_column_width(col=list(range(len(results_df.columns))))
plt.tight_layout()
plt.savefig('energy_usage_table.png', bbox_inches='tight')
plt.close()
print("Saved table as energy_usage_table.png")