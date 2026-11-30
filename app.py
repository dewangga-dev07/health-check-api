from flask import Flask
import redis

app = Flask(__name__)
data = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/visit")
def visit():
    jumlah = data.incr("visit")
    return {"visit": jumlah}

@app.route("/info")
def info():
	return {"nama": "Dewangga Putra Wibawa", "status": "Siswa SMKN 2 Yogyakarta"}

@app.route("/skills")
def skills():
	return {
		"skills" : ["Docker", "Github Actions", "Linux", "SSH"],
		"status" : "Siap PKL Di Coding Collective!"
	}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

ini_variabel_ngaco_tanpa_tanda_kutip = "ini pasti error
