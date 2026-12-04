
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kalkulator Bangun Ruang</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eaf0f8;
            text-align: center;
            padding: 30px;
        }

        .container {
            background: white;
            max-width: 450px;
            margin: auto;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 3px 10px #aaa;
        }

        h1 {
            color: #174ea6;
        }

        select, input {
            width: 90%;
            padding: 12px;
            margin: 8px;
            border: 1px solid #ccc;
            border-radius: 6px;
        }

        button {
            padding: 12px 20px;
            margin: 8px;
            border: none;
            border-radius: 6px;
            background: #174ea6;
            color: white;
            cursor: pointer;
        }

        .reset {
            background: #dc2626;
        }

        .hasil {
            background: #e5efff;
            padding: 15px;
            margin-top: 15px;
            border-radius: 8px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Kalkulator Bangun Ruang</h1>
    <p>Hitung Volume dan Luas Permukaan</p>

    <select id="bangun" onchange="tampilkanInput()">
        <option value="">Pilih Bangun Ruang</option>
        <option value="kubus">Kubus</option>
        <option value="tabung">Tabung</option>
        <option value="bola">Bola</option>
        <option value="kerucut">Kerucut</option>
    </select>

    <div id="inputDimensi"></div>

    <button onclick="hitung()">Hitung</button>
    <button class="reset" onclick="reset()">Reset</button>

    <div class="hasil">
        <h3>Hasil Perhitungan</h3>
        <p id="volume">Volume: -</p>
        <p id="luas">Luas Permukaan: -</p>
    </div>

</div>

<script>

function tampilkanInput() {
    let bangun = document.getElementById("bangun").value;
    let input = document.getElementById("inputDimensi");

    input.innerHTML = "";

    if (bangun === "kubus") {
        input.innerHTML = `
            <input type="number" id="sisi"
            placeholder="Masukkan panjang sisi">
        `;
    }

    else if (bangun === "tabung") {
        input.innerHTML = `
            <input type="number" id="jari"
            placeholder="Masukkan jari-jari">
            <input type="number" id="tinggi"
            placeholder="Masukkan tinggi">
        `;
    }

    else if (bangun === "bola") {
        input.innerHTML = `
            <input type="number" id="jari"
            placeholder="Masukkan jari-jari">
        `;
    }

    else if (bangun === "kerucut") {
        input.innerHTML = `
            <input type="number" id="jari"
            placeholder="Masukkan jari-jari">
            <input type="number" id="tinggi"
            placeholder="Masukkan tinggi">
        `;
    }
}

function hitung() {
    let bangun = document.getElementById("bangun").value;
    let volume = 0;
    let luas = 0;
    let r, t, s;

    if (bangun === "kubus") {
        s = Number(document.getElementById("sisi").value);

        if (s <= 0) return alert("Masukkan sisi yang valid!");

        volume = s * s * s;
        luas = 6 * s * s;
    }

    else if (bangun === "tabung") {
        r = Number(document.getElementById("jari").value);
        t = Number(document.getElementById("tinggi").value);

        if (r <= 0 || t <= 0)
            return alert("Masukkan ukuran yang valid!");

        volume = Math.PI * r * r * t;
        luas = 2 * Math.PI * r * (r + t);
    }

    else if (bangun === "bola") {
        r = Number(document.getElementById("jari").value);

        if (r <= 0) return alert("Masukkan jari-jari yang valid!");

        volume = (4 / 3) * Math.PI * r * r * r;
        luas = 4 * Math.PI * r * r;
    }

    else if (bangun === "kerucut") {
        r = Number(document.getElementById("jari").value);
        t = Number(document.getElementById("tinggi").value);

        if (r <= 0 || t <= 0)
            return alert("Masukkan ukuran yang valid!");

        let garisPelukis = Math.sqrt(r * r + t * t);

        volume = (1 / 3) * Math.PI * r * r * t;
        luas = Math.PI * r * (r + garisPelukis);
    }

    else {
        return alert("Pilih bangun ruang terlebih dahulu!");
    }

    document.getElementById("volume").innerText =
        "Volume: " + volume.toFixed(2);

    document.getElementById("luas").innerText =
        "Luas Permukaan: " + luas.toFixed(2);
}

function reset() {
    document.getElementById("bangun").value = "";
    document.getElementById("inputDimensi").innerHTML = "";

    document.getElementById("volume").innerText = "Volume: -";
    document.getElementById("luas").innerText =
        "Luas Permukaan: -";
}

</script>

</body>
</html>
