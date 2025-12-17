-- Script to take a Full iICE Database Back up. Please Replace the YYYY_MM_DD with the Current Date. 
BACKUP Database iICE_PRD
TO DISK = 'D:\Program Files\Microsoft SQL Server\MSSQL10_50.MSSQLSERVER\MSSQL\Backup\iICE_Prd_YYYY_MM_DD_FBK.bak'
WITH STATS
GO