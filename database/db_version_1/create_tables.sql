/* ******************************************
   Create the categories and expenses tables.
   Each expense points to one category row.
********************************************/

USE `expense_tracker`;

--
-- Table structure for table `categories`
--
CREATE TABLE IF NOT EXISTS `categories` (
  `id` int UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name_unique` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Store expense categories.';

--
-- Table structure for table `expenses`
--
-- expense_date is varchar(10) in yyyy-mm-dd form, so dates
-- sort and compare correctly as text.
-- amount is DECIMAL(10,2): exact money values with two decimal places.
--
CREATE TABLE IF NOT EXISTS `expenses` (
  `id` int UNSIGNED NOT NULL AUTO_INCREMENT,
  `expense_date` varchar(10) NOT NULL,
  `category_id` int UNSIGNED NOT NULL,
  `description` varchar(100) NOT NULL,
  `amount` decimal(10,2) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `category_id_fk_constraint` (`category_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Store expense data.';

--
-- Constraints for table `expenses`
--   `category_id` -> `categories`.`id`
-- RESTRICT stops a category from being deleted while
-- expenses still use it.
--
ALTER TABLE `expenses`
  ADD CONSTRAINT `category_id_fk_constraint` FOREIGN KEY (`category_id`)
  REFERENCES `categories` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE;
  