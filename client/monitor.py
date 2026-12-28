# CoreMetric - Learning code
import psutil
from datetime import datetime

# Fixed facts (read once)
cpu_name = "AMD Ryzen 7 9800X3D"
cpu_cores = psutil.cpu_count(logical=False)
cpu_threads = psutil.cpu_count()
gpu_name = "NVIDIA GeForce RTX 5070 Ti"
gpu_vram_gb = 16
screen_width = 3440
screen_height = 1440
is_overclocked = False
pixels_total = screen_width * screen_height
monitor_refresh_hz = 240
ram = psutil.virtual_memory()
ram_total = round(ram.total / 1024**3, 1)

# Hardware summary (printed once)
print("CoreMetric hardware summary")
print(f"CPU: {cpu_name} ({cpu_cores} cores, {cpu_threads} threads)")
print(f"GPU: {gpu_name} ({gpu_vram_gb} GB VRAM)")
print(f"Screen: {screen_width} x {screen_height} ({pixels_total} pixels)")
print(f"Monitor Refresh Rate: {monitor_refresh_hz} Hz")
print(f"Overclocked: {is_overclocked}")
print(f"RAM: {ram_total} GB")

# Live readings (repeat until Ctrl+C)
print("Live readings (press Ctrl+C to stop)")

while True:
    timestamp = datetime.now().strftime("%H:%M:%S")
    cpu_usage_percent = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    ram_used = round((ram.total - ram.available) / 1024**3, 1)
    print(f"CPU: {cpu_usage_percent}% | RAM: {ram_used} GB of {ram_total} GB ({ram.percent}%)")
    print(f"{timestamp} | CPU: {cpu_usage_percent}% | RAM: {ram_used} GB of {ram_total} GB ({ram.percent}%)")