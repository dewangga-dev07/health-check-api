import subprocess

def cek_docker():
	print("=== Cek Status Docker ===")


	try:
		subprocess.run(["docker", "info"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
		print("Docker sedang berjalan.")

		print("\n=== Daftar Container Yang Jalan ===")
		subprocess.run(["docker", "ps", "--format", "table {{.Names}}\t{{.Status}}"])


	except subprocess.CalledProcessError:
		print("Docker MATI atau tidak terinstall.")
		print("Silahkan nyalakan Docker dulu.")


cek_docker()
