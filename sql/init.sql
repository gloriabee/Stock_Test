-- init.sql

-- -------------------------------
-- Create database if not exists
-- -------------------------------
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'StockDB')
BEGIN
    CREATE DATABASE StockDB;
END
GO

-- -------------------------------
-- Use the database
-- -------------------------------
USE StockDB;
GO

-- -------------------------------
-- Table: TickPrices
-- -------------------------------
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='TickPrices' AND xtype='U')
CREATE TABLE TickPrices (
    TIMESTAMP DATETIME2 NOT NULL,
    TICKER NVARCHAR(50) NOT NULL,
    PRICE FLOAT NOT NULL,
    VOLUME FLOAT NULL,
    EXCHANGE NVARCHAR(50) NULL
    CONSTRAINT PK_TickPrices PRIMARY KEY (TIMESTAMP, TICKER)
);
GO

-- -------------------------------
-- Table: OneMinBars
-- -------------------------------
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='OneMinBars' AND xtype='U')
CREATE TABLE OneMinBars (
    TIMESTAMP DATETIME2 NOT NULL,
    TICKER NVARCHAR(50) NOT NULL,
    FIRST FLOAT NOT NULL,
    HIGH FLOAT NOT NULL,
    LOW FLOAT NOT NULL,
    LAST FLOAT NOT NULL,
    CONSTRAINT PK_OneMinBars PRIMARY KEY (Timestamp,Ticker)
);
GO
