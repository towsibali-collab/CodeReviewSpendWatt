USE [iICE_UAT_Staging]
GO

--=====================================================================================
-- iICE to iICE Staging Partial Batch
--=====================================================================================

DECLARE @batchType char(1)
DECLARE @batchName varchar(255)
DECLARE @iceOrganisationNamePattern varchar(255)
DECLARE @icePerspectiveName varchar(255)
DECLARE @targetSchema varchar(255)
DECLARE @allowOldSchema bit
DECLARE @iceNodeStatus tinyint
DECLARE @iceDeleted char(1)

EXECUTE [iICE_UAT_Staging].[dbo].[usp_ExecuteStagingBatch] 
   @batchType = 'D'
  ,@batchName = 'ERPExport'
  ,@iceOrganisationNamePattern = 'SAPL[_]%'
  ,@icePerspectiveName = 'xItem (Published)' 
  ,@targetSchema = 'ICEMAN' 
  ,@allowOldSchema = 1
  ,@iceNodeStatus = 0
  ,@iceDeleted = 'N'
GO