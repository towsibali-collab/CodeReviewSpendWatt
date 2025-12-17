-- SQL Script to Refresh the iICE Non Production Database [iICE_HIP] with a copy of the Production Database
RESTORE DATABASE [iICE_HIP]
FROM DISK = 'D:\Program Files\Microsoft SQL Server\MSSQL10_50.MSSQLSERVER\MSSQL\Backup\iICE_PRD_YYYY_MM_DD_FBK.bak' 
WITH REPLACE,STATS
GO

-- SQL Script to Refresh the iICE Non Production Database [iICE_HIP2] with a copy of the Production Database
RESTORE DATABASE [iICE_HIP2]
FROM DISK = 'D:\Program Files\Microsoft SQL Server\MSSQL10_50.MSSQLSERVER\MSSQL\Backup\iICE_PRD_YYYY_MM_DD_FBK.bak' 
WITH REPLACE,STATS
GO

