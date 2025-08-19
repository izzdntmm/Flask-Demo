from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        nama = request.form.get("nama")
        pesan = request.form.get("pesan")
        return render_template("result.html", nama=nama, pesan=pesan)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
