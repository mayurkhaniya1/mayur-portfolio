-- MySQL Database Schema structure for Mayur Khaniya Portfolio
-- Generated for Django + MySQL setup

CREATE DATABASE IF NOT EXISTS `mayur_portfolio` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `mayur_portfolio`;

-- 1. Custom User Profile Table
CREATE TABLE IF NOT EXISTS `authentication_customuser` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `password` VARCHAR(128) NOT NULL,
    `last_login` DATETIME NULL,
    `is_superuser` TINYINT(1) NOT NULL,
    `username` VARCHAR(150) NOT NULL UNIQUE,
    `first_name` VARCHAR(150) NOT NULL,
    `last_name` VARCHAR(150) NOT NULL,
    `email` VARCHAR(254) NOT NULL,
    `is_staff` TINYINT(1) NOT NULL,
    `is_active` TINYINT(1) NOT NULL,
    `date_joined` DATETIME NOT NULL,
    `bio` TEXT NULL,
    `profile_picture` VARCHAR(100) NULL,
    `github_url` VARCHAR(200) NULL,
    `linkedin_url` VARCHAR(200) NULL,
    `twitter_url` VARCHAR(200) NULL,
    `whatsapp_number` VARCHAR(20) NULL,
    `title` VARCHAR(100) NOT NULL DEFAULT 'AI Automation Engineer & Django Developer'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Services Table
CREATE TABLE IF NOT EXISTS `main_service` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `title` VARCHAR(100) NOT NULL,
    `description` TEXT NOT NULL,
    `icon_class` VARCHAR(50) NOT NULL,
    `order` INT NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Projects Table
CREATE TABLE IF NOT EXISTS `main_project` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `title` VARCHAR(200) NOT NULL,
    `description` TEXT NOT NULL,
    `image` VARCHAR(100) NULL,
    `tags` VARCHAR(200) NOT NULL,
    `github_url` VARCHAR(200) NULL,
    `demo_url` VARCHAR(200) NULL,
    `order` INT NOT NULL DEFAULT 0,
    `created_at` DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. Testimonials Table
CREATE TABLE IF NOT EXISTS `main_testimonial` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(100) NOT NULL,
    `role` VARCHAR(150) NOT NULL,
    `quote` TEXT NOT NULL,
    `image` VARCHAR(100) NULL,
    `rating` INT NOT NULL DEFAULT 5,
    `created_at` DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 5. Contact Inquiries Table
CREATE TABLE IF NOT EXISTS `main_contactmessage` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(100) NOT NULL,
    `email` VARCHAR(254) NOT NULL,
    `subject` VARCHAR(200) NOT NULL,
    `message` TEXT NOT NULL,
    `is_read` TINYINT(1) NOT NULL DEFAULT 0,
    `created_at` DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. Appointment Booking Table
CREATE TABLE IF NOT EXISTS `main_appointmentbooking` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(100) NOT NULL,
    `email` VARCHAR(254) NOT NULL,
    `whatsapp_number` VARCHAR(20) NULL,
    `date` DATE NOT NULL,
    `time_slot` VARCHAR(5) NOT NULL,
    `notes` TEXT NULL,
    `status` VARCHAR(10) NOT NULL DEFAULT 'pending',
    `created_at` DATETIME NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 7. Blog Categories Table
CREATE TABLE IF NOT EXISTS `blog_category` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(100) NOT NULL,
    `slug` VARCHAR(100) NOT NULL UNIQUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 8. Blog Posts Table
CREATE TABLE IF NOT EXISTS `blog_blogpost` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `title` VARCHAR(200) NOT NULL,
    `slug` VARCHAR(200) NOT NULL UNIQUE,
    `summary` TEXT NOT NULL,
    `body` TEXT NOT NULL,
    `image` VARCHAR(100) NULL,
    `read_time` INT NOT NULL DEFAULT 5,
    `status` VARCHAR(10) NOT NULL DEFAULT 'draft',
    `created_at` DATETIME NOT NULL,
    `updated_at` DATETIME NOT NULL,
    `author_id` BIGINT NOT NULL,
    `category_id` BIGINT NULL,
    FOREIGN KEY (`author_id`) REFERENCES `authentication_customuser` (`id`) ON DELETE CASCADE,
    FOREIGN KEY (`category_id`) REFERENCES `blog_category` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 9. Blog Comments Table
CREATE TABLE IF NOT EXISTS `blog_comment` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(100) NOT NULL,
    `email` VARCHAR(254) NOT NULL,
    `body` TEXT NOT NULL,
    `active` TINYINT(1) NOT NULL DEFAULT 1,
    `created_at` DATETIME NOT NULL,
    `post_id` BIGINT NOT NULL,
    FOREIGN KEY (`post_id`) REFERENCES `blog_blogpost` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
