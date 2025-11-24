-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Aug 24, 2025 at 05:33 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `market-basket-analysis`
--

-- --------------------------------------------------------

--
-- Table structure for table `menu`
--

CREATE TABLE `menu` (
  `id_menu` int(11) NOT NULL,
  `kategori` varchar(50) NOT NULL,
  `nama_produk` varchar(100) NOT NULL,
  `harga` int(11) NOT NULL,
  `status` enum('aktif','nonaktif') NOT NULL DEFAULT 'aktif',
  `deskripsi` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `menu`
--

INSERT INTO `menu` (`id_menu`, `kategori`, `nama_produk`, `harga`, `status`, `deskripsi`, `created_at`, `updated_at`) VALUES
(1, 'COFFEE', 'Espresso', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(2, 'COFFEE', 'Sanger Mini', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(3, 'COFFEE', 'Sanger', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(4, 'COFFEE', 'Black', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(5, 'COFFEE', 'Americano', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(6, 'COFFEE', 'Latte Art', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(7, 'COFFEE', 'Cappucino', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(8, 'COFFEE', 'Tubruk', 8000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(9, 'COFFEE', 'Iced Cappucino', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(10, 'COFFEE', 'Iced Long Black', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(11, 'COFFEE', 'Iced Sanger', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(12, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Coffee Apel', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(13, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Coffee Lemon', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(14, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Coffee Aren', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(15, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Coffee Pandan', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(16, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Vanilla Latte', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(17, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Caramel Latte', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(18, 'HITAM_PUTIH_NEW_ERA', 'Hitam Putih Hazelnut Latte', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(19, 'NON_COFFEE', 'Hot Chocolate', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(20, 'NON_COFFEE', 'Hot Lemon Tea', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(21, 'NON_COFFEE', 'Hot Green Tea', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(22, 'NON_COFFEE', 'Hot Milk', 8000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(23, 'NON_COFFEE', 'Hot Tea', 5000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(24, 'NON_COFFEE', 'Hot Milk Green Tea', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(25, 'NON_COFFEE', 'Hot Milk Tea', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(26, 'NON_COFFEE', 'Hot Teh Tarik', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(27, 'NON_COFFEE', 'Hot Wing/TST', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(28, 'NON_COFFEE', 'Iced Chocolate', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(29, 'NON_COFFEE', 'Iced Lemon Tea', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(30, 'NON_COFFEE', 'Iced Green Tea', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(31, 'NON_COFFEE', 'Iced Milk', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(32, 'NON_COFFEE', 'Iced Tea', 8000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(33, 'NON_COFFEE', 'Iced Milk Green Tea', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(34, 'NON_COFFEE', 'Iced Milk Tea', 10000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(35, 'FOOD_SNACK', 'Ayam Geprek HP+Nasi Putih', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(36, 'FOOD_SNACK', 'Ayam Geprek HP+Nasi Goreng', 20000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(37, 'FOOD_SNACK', 'Nasi Goreng Telur', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(38, 'FOOD_SNACK', 'Indomie Kuah Telur', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(39, 'FOOD_SNACK', 'Indomie Goreng Telur', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(40, 'FOOD_SNACK', 'Indomie Nyemek Telur', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(41, 'FOOD_SNACK', 'Nugget Goreng', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(42, 'FOOD_SNACK', 'Kentang Goreng', 12000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(43, 'FOOD_SNACK', 'Kue', 2000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(44, 'JUICE', 'Alpukat', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(45, 'JUICE', 'Sirsak', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(46, 'JUICE', 'Wartel', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(47, 'JUICE', 'Nanas', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(48, 'JUICE', 'Jeruk', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(49, 'JUICE', 'Mangga', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(50, 'JUICE', 'Tomat', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(51, 'JUICE', 'Timun', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(52, 'JUICE', 'Terong', 13000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(53, 'JUICE', 'Wartel+Nanas', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11'),
(54, 'JUICE', 'Wartel+Jeruk', 15000, 'aktif', NULL, '2025-08-22 02:54:11', '2025-08-22 02:54:11');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id_user` int(11) NOT NULL,
  `nama_user` varchar(100) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id_user`, `nama_user`, `username`, `password`, `created_at`, `updated_at`) VALUES
(1, 'Admin', 'admin', 'admin', '2025-08-21 14:58:43', '2025-08-21 14:58:43');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `menu`
--
ALTER TABLE `menu`
  ADD PRIMARY KEY (`id_menu`),
  ADD KEY `idx_kategori` (`kategori`),
  ADD KEY `idx_status` (`status`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id_user`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `unique_username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `menu`
--
ALTER TABLE `menu`
  MODIFY `id_menu` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=55;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id_user` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
