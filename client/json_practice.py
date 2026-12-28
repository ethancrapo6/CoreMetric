import json

reading = {
    "timestamp": "2026-12-28T17:10:00",
    "cpu_percent": 13.5,
    "ram_used_gb": 20.9,
    "gpu_available": True,
    "gpu_temp_c": None,
}

print(reading)
print(json.dumps(reading))
print(reading["cpu_percent"])
