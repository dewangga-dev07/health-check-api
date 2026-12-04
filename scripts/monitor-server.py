import shutil
import psutil

total, used, free = shutil.disk_usage("/")
persen_disk = (used/total) * 100

ram = psutil.virtual_memory()
persen_ram = ram.percent

persen_cpu = psutil.cpu_percent(interval=1)

print("=== STATUS SERVER ===")
print(f"Disk Terpakai: {persen_disk:.2f}%")
print(f"RAM Terpakai: {persen_ram}%")
print(f"CPU Terpakai: {persen_cpu}%")

if persen_disk > 80 or persen_ram > 80:
	print("Warning: Resource hampir penuh!! Segera cek server.")
else:
	print("Server aman terkendali.")
