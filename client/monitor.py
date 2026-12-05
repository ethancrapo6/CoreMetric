# CoreMetric - Learning code
import psutil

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


#Live readings
cpu_usage_percent = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory()
ram_used = round((ram.total - ram.available) / 1024**3, 1)
ram_total = round(ram.total / 1024 ** 3, 1)

print("CoreMetric hardware summary")
print(f"CPU: {cpu_name} ({cpu_cores} cores, {cpu_threads} threads)")
print(f"GPU: {gpu_name} ({gpu_vram_gb} GB VRAM)")
print(f"Screen: {screen_width} x {screen_height} ({pixels_total} pixels)")
print(f"Monitor Refresh Rate: {monitor_refresh_hz} Hz")
print(f"Overclocked: {is_overclocked}") 
print(f"CPU usage: {cpu_usage_percent}%")
print(f"RAM: {ram_used} GB used of {ram_total} GB ({ram.percent}%)")