Select * from [dbo].[FPISummaryHG]

Select * from [dbo].[FPISummaryIICE]

Select * from [dbo].[FPISummarySC]

INSERT INTO [dbo].[iICE_Staging] (WebSegment, WebSubSegment, ItemCode, ItemDescriptionWeb, ItemNameWeb, BrandDescription, CookingHintsAndtips, CookingInstructions, ProductDescriptionWeb, ProductIngredients, PackSize, ServingSize, ServingsPerPackage, Claims, Nutrition, PublishDate, UnPublishDate, ChangeFlag, Images, Thumbnail, Introduction, TransferredDate)
SELECT WebSegment, WebSubSegment, ItemCode, ItemDescriptionWeb, ItemNameWeb, BrandDescription, CookingHintsAndtips, CookingInstructions, ProductDescriptionWeb, ProductIngredients, PackSize, ServingSize, ServingsPerPackage, Claims, Nutrition, PublishDate, UnPublishDate, ChangeFlag, Images, Thumbnail, Introduction, GETDATE()
FROM [dbo].[Sitecore]

Select * from [dbo].[HG_PDM]

Select * from [dbo].[iICE_Staging]

Select * from [dbo].[Sitecore]


IF exists (SELECT 1 FROM [dbo].[FPISummaryHG] where left(date,11)=  CAST(getdate() AS DATE) ) 
Print 'Record exits - Update' ELSE Print 'Record doesn''t exist - Insert'

IF exists (SELECT 1 FROM [dbo].[FPISummary] where left(FPIDate,11)=  CAST(getdate() AS DATE)) 
Print 'Record exits - Update' ELSE Print 'Record doesn''t exist - Insert'

Select CAST ('2018-01-30 14:23:58.840' AS DATE)

Select CAST(getdate() AS DATE) 

Select left(FPIDate,11)
FROM [dbo].[FPISummary]