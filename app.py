from flask import Flask, request, render_template, redirect, url_for
import mysql.connector

def konek():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "python_absensi"
    )

app = Flask(__name__)

@app.route("/")
def beranda():
    return render_template("beranda.html")

@app.route("/siswa")
def siswa():
    return render_template("siswa.html")

@app.route("/inputsiswa", methods = ["POST"])
def inputsiswa():
    if request.method == "POST":
        nisn = request.form["nisn"]
        nama = request.form["nama"]
        kelas = request.form["kelas"]
        jurusan = request.form["jurusan"]
        jenkel = request.form["jenkel"]

        koneksi = konek()
        cursor = koneksi.cursor()
        cursor.execute("INSERT INTO siswaID (nisn, nama, kelas, jurusan, jenkel) " \
        "VALUES (%s, %s, %s, %s, %s)", (nisn, nama, kelas, jurusan, jenkel))
        koneksi.commit()
        cursor.close()
        koneksi.close()

    return redirect(url_for("datasiswa"))

@app.route("/datasiswa", methods = ["GET"])
def datasiswa():

    koneksi = konek()
    cursor = koneksi.cursor(dictionary=True)
    cursor.execute("SELECT * FROM siswaID")
    data = cursor.fetchall()
    cursor.close()
    koneksi.close()

    return render_template("datasiswa.html", data=data)

@app.route("/editsiswa/<int:id>", methods=["GET"])
def editsiswa(id):
    koneksi = konek()
    cursor = koneksi.cursor(dictionary=True)

    cursor.execute("SELECT * FROM siswaID WHERE idsiswa=%s", (id,))
    data = cursor.fetchone()
    cursor.close()
    koneksi.close()

    return render_template("editsiswa.html", data=data)

@app.route("/siswasimpan", methods=["POST"])
def siswaname():
    if request.method == "POST":
        idsiswa = request.form["idsiswa"]
        nisn = request.form["nisn"]
        nama = request.form["nama"]
        kelas = request.form["kelas"]
        jurusan = request.form["jurusan"]
        jenkel = request.form["jenkel"]

        koneksi = konek()
        cursor = koneksi.cursor(dictionary=True)
        cursor.execute("UPDATE siswaID SET nisn=%s, nama=%s, kelas=%s, jurusan=%s, jenkel=%s WHERE idsiswa=%s", (nisn,nama,kelas,jurusan,jenkel, idsiswa))
        koneksi.commit()
        cursor.close()
        koneksi.close()

        return redirect(url_for("datasiswa"))

@app.route("/deletesiswa/<int:id>", methods = ["GET","POST"])
def deletesiswa(id):
    koneksi = konek()
    cursor = koneksi.cursor()

    cursor.execute("DELETE FROM absen_harian WHERE idsiswa=%s", (id,))
    cursor.execute("DELETE FROM siswaID WHERE idsiswa=%s", (id,))
    koneksi.commit()
    cursor.close()
    koneksi.close()
    
    return redirect(url_for("datasiswa"))

@app.route("/laporan", methods=["GET", "POST"])
def laporan():
        tanggal = request.args.get('tanggal')
        
        koneksi = konek()
        cursor = koneksi.cursor(dictionary=True)

        if tanggal:
            cursor.execute("SELECT a.*, s.nama FROM absen_harian a JOIN siswaID s ON a.idsiswa=s.idsiswa WHERE a.tanggal = %s", (tanggal,))
        else:
            cursor.execute("SELECT a.*, s.nama FROM absen_harian a JOIN siswaID s ON a.idsiswa=s.idsiswa")
            
        data = cursor.fetchall()
        cursor.close()
        koneksi.close()

        return render_template("laporan.html", data=data)

@app.route("/editlaporan/<int:id>", methods=["GET"])
def editlaporan(id):
    koneksi = konek()
    cursor = koneksi.cursor(dictionary=True)

    cursor.execute("SELECT a.*, s.nama FROM absen_harian a JOIN siswaID s ON a.idsiswa=s.idsiswa WHERE idabsen=%s", (id,))
    data = cursor.fetchone()
    cursor.close()
    koneksi.close()

    return render_template("editlaporan.html", data=data)

@app.route("/laporansimpan", methods=["POST"])
def idlaporan():
    if request.method == "POST":
        idabsen = request.form["idabsen"]
        tanggal = request.form["tanggal"]
        tgl_masuk = request.form["tgl_masuk"]
        tgl_pulang = request.form["tgl_pulang"]
        status_masuk = request.form["status_masuk"]
        status_pulang = request.form["status_pulang"]
        status = request.form["status"]

        koneksi = konek()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE absen_harian SET tgl_masuk=%s, tgl_pulang=%s, status_masuk=%s, status_pulang=%s, status=%s, tanggal=%s WHERE idabsen=%s", (tgl_masuk, tgl_pulang, status_masuk, status_pulang, status, tanggal, idabsen))
        koneksi.commit()
        cursor.close()
        koneksi.close()

        return redirect(url_for("laporan"))

@app.route("/absensi/<int:id>", methods = ["GET","POST"])
def absensi(id):
    if request.method == "POST":
        tanggal = request.form["tanggal"]
        tanggalsplit = tanggal.split("T")
        tanggalreal = tanggalsplit[0]
        time = tanggalsplit[1]
        statuskehadiran = request.form["statuskehadiran"]
        status = request.form["status"]
        tgl_masuk = "00:00:00"
        tgl_pulang = "00:00:00"
        status_masuk = "0"
        status_pulang = "0"
        
        if statuskehadiran == "masuk":
            tgl_masuk = time
            status_masuk = "1"
        elif statuskehadiran == "pulang":
            tgl_pulang = time
            status_pulang = "1"

        koneksi = konek()
        cursor = koneksi.cursor()
        cursor.execute("SELECT * FROM absen_harian WHERE idsiswa=%s AND tanggal=%s", (id, tanggalreal))
        data = cursor.fetchone()

        if data :
            cursor.execute("UPDATE absen_harian SET tgl_pulang=%s, status_pulang=%s", (tgl_pulang, status_pulang))
            koneksi.commit()
            cursor.close()
            koneksi.close()
        else :
            cursor.execute("INSERT INTO absen_harian (idsiswa, tgl_masuk, tgl_pulang, status_masuk, status_pulang, status, tanggal) VALUES (%s, %s, %s, %s, %s, %s, %s)", (id, tgl_masuk, tgl_pulang, status_masuk, status_pulang, status, tanggalreal))
            koneksi.commit()
            cursor.close()
            koneksi.close()

    return render_template("absensi.html")

@app.route("/deleteabsensi/<int:id>", methods = ["GET","POST"])
def deleteabsensi(id):
    koneksi = konek()
    cursor = koneksi.cursor()

    cursor.execute("DELETE FROM absen_harian WHERE idabsen=%s", (id,))
    koneksi.commit()
    cursor.close()
    koneksi.close()
    
    return redirect(url_for("laporan"))


if __name__ == "__main__":
    app.run(debug=True, port='5001')