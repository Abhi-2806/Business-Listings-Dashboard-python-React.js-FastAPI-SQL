CREATE DATABASE business_listings;

use business_listings

-- 2. Create Table

CREATE TABLE listing_master (
    id INT IDENTITY(1,1) PRIMARY KEY,
    business_name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    address VARCHAR(MAX),
    phone VARCHAR(50),
    source VARCHAR(50) NOT NULL,
    created_at DATETIME DEFAULT GETDATE()
);

--3. Inserting data into the table

use business_listings

INSERT INTO listing_master (business_name, category, city, address, phone, source)
SELECT business_name, category, city, address, phone, source
FROM listing_master_staging;

-- Remove temporary staging table
DROP TABLE listing_master_staging;

-- Verify row count and sample records
SELECT COUNT(*) AS Total_Rows FROM listing_master;
SELECT TOP 10 * FROM listing_master;
