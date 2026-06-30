from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Dummy "model" prediksi pemesanan roti.
# Logika sederhana: kombinasi hari, cuaca, dan jenis roti
# digunakan untuk menghasilkan angka prediksi (bukan ML asli, cuma simulasi).

HARGA_DASAR = {
    "Roti Tawar": 50,
    "Roti Coklat": 35,
    "Roti Keju": 30,
    "Donat": 60,
    "Croissant": 25,
}

FAKTOR_HARI = {
    "Senin": 0.8,
    "Selasa": 0.85,
    "Rabu": 0.9,
    "Kamis": 0.9,
    "Jumat": 1.1,
    "Sabtu": 1.4,
    "Minggu": 1.3,
}

FAKTOR_CUACA = {
    "Cerah": 1.2,
    "Berawan": 1.0,
    "Hujan": 0.7,
}


def prediksi_pemesanan(jenis_roti, hari, cuaca):
    """Hitung dummy prediksi jumlah pemesanan roti."""
    base = HARGA_DASAR.get(jenis_roti, 40)
    faktor_hari = FAKTOR_HARI.get(hari, 1.0)
    faktor_cuaca = FAKTOR_CUACA.get(cuaca, 1.0)

    # tambahkan sedikit random noise supaya terasa "dinamis"
    noise = random.uniform(0.9, 1.1)

    hasil = base * faktor_hari * faktor_cuaca * noise
    return round(hasil)


@app.route("/", methods=["GET", "POST"])
def index():
    hasil_prediksi = None
    form_data = {
        "jenis_roti": "Roti Tawar",
        "hari": "Senin",
        "cuaca": "Cerah",
    }

    if request.method == "POST":
        jenis_roti = request.form.get("jenis_roti")
        hari = request.form.get("hari")
        cuaca = request.form.get("cuaca")

        form_data["jenis_roti"] = jenis_roti
        form_data["hari"] = hari
        form_data["cuaca"] = cuaca

        hasil_prediksi = prediksi_pemesanan(jenis_roti, hari, cuaca)

    return render_template(
        "index.html",
        jenis_roti_list=list(HARGA_DASAR.keys()),
        hari_list=list(FAKTOR_HARI.keys()),
        cuaca_list=list(FAKTOR_CUACA.keys()),
        hasil_prediksi=hasil_prediksi,
        form_data=form_data,
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
