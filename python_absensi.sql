-- phpMyAdmin SQL Dump
-- version 5.2.1deb3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Waktu pembuatan: 23 Des 2025 pada 13.16
-- Versi server: 8.0.44-0ubuntu0.24.04.2
-- Versi PHP: 8.3.6

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `python_absensi`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `absen_harian`
--

CREATE TABLE `absen_harian` (
  `idabsen` int NOT NULL,
  `idsiswa` int NOT NULL,
  `tanggal` date DEFAULT NULL,
  `tgl_masuk` time DEFAULT NULL,
  `tgl_pulang` time DEFAULT NULL,
  `status_masuk` enum('0','1') NOT NULL DEFAULT '0',
  `status_pulang` enum('0','1') NOT NULL DEFAULT '0',
  `status` enum('tk','masuk','alpha','izin') NOT NULL DEFAULT 'tk'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data untuk tabel `absen_harian`
--

INSERT INTO `absen_harian` (`idabsen`, `idsiswa`, `tanggal`, `tgl_masuk`, `tgl_pulang`, `status_masuk`, `status_pulang`, `status`) VALUES
(5, 9, '2025-09-30', '11:05:00', '01:22:00', '1', '1', 'masuk'),
(7, 10, '2025-09-29', '08:28:00', '01:22:00', '0', '1', 'masuk'),
(8, 11, '2025-09-30', '08:55:00', '01:22:00', '0', '1', 'izin'),
(10, 11, '2025-12-02', '01:16:00', '01:23:00', '0', '0', 'masuk');

-- --------------------------------------------------------

--
-- Struktur dari tabel `siswaID`
--

CREATE TABLE `siswaID` (
  `idsiswa` int NOT NULL,
  `nama` varchar(255) NOT NULL,
  `kelas` varchar(255) NOT NULL,
  `jurusan` varchar(255) NOT NULL,
  `jenkel` varchar(255) DEFAULT NULL,
  `nisn` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data untuk tabel `siswaID`
--

INSERT INTO `siswaID` (`idsiswa`, `nama`, `kelas`, `jurusan`, `jenkel`, `nisn`) VALUES
(9, 'raka', '11', 'TKJ', 'Laki-laki', '12321'),
(10, 'budi', '11', 'IPA', 'Laki-laki', '12322'),
(11, 'erza', '11', 'TKJ', 'Laki-laki', '12323'),
(12, 'raka', '12', 'Keperawatan', 'Laki-laki', '23123213');

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `absen_harian`
--
ALTER TABLE `absen_harian`
  ADD PRIMARY KEY (`idabsen`),
  ADD KEY `idsiswa` (`idsiswa`);

--
-- Indeks untuk tabel `siswaID`
--
ALTER TABLE `siswaID`
  ADD PRIMARY KEY (`idsiswa`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `absen_harian`
--
ALTER TABLE `absen_harian`
  MODIFY `idabsen` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT untuk tabel `siswaID`
--
ALTER TABLE `siswaID`
  MODIFY `idsiswa` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `absen_harian`
--
ALTER TABLE `absen_harian`
  ADD CONSTRAINT `absen_harian_ibfk_1` FOREIGN KEY (`idsiswa`) REFERENCES `siswaID` (`idsiswa`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
