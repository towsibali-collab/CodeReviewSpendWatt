import logging, sys, traceback
runEditRuleWithName("SAPLRuleLogging")

logging.info("Running FG Save Comment To History")

##FG Save Comment To History##
## Triggered from a FG Change Submit button ###




## Constants 

currentTaskName = getCurrentTaskName()
nodeId = getCurrentNodeId()
#comments  = getAttributeValue(nodeId, 'xRequestorComments')

#Edit Rules
exec(getEditRuleWithName('xFormFunctions'), globals())
exec(getEditRuleWithName('Constants_and_Functions'), globals())



####################################################

def saveFGChangeCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)
   
    logging.debug('### Task name passed: %s' %currentTaskName)
    logging.debug('### Get Current Task name %s' %getCurrentTaskName())

    ####### STAGES FOR FG CHANGE ########

    try:

        if currentTaskName == 'Initiator':
            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xRequestorComments: %s' %getAttributeValue(nodeId, 'xRequestorComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xRequestorComments'))
            
            logging.debug('have saved the Requestors comments to History')

            currentTaskName = ''
            
            
        if currentTaskName == 'SFT Admin':
            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xRequestorComments: %s' %getAttributeValue(nodeId, 'xRequestorComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xRequestorComments'))
            
            logging.debug('have saved the Requestors comments to History')

            currentTaskName = ''


        if currentTaskName == 'Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xMarketingComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the Marketing comment to History')

            currentTaskName = ''
        

        
        elif currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDemandComments: %s' %getAttributeValue(nodeId, 'xDemandComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDemandComments'))
            setAttributeValue(nodeId, "xDemandComments", None)
            
            logging.debug('have saved the demand comment to History')

            currentTaskName = ''



        elif currentTaskName == 'Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSupplyChainFinanceComments: %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the Finance comment to History')

            currentTaskName = ''



        elif currentTaskName == 'Quality':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xCustomerServiceComments: %s' %getAttributeValue(nodeId, 'xCustomerServiceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xCustomerServiceComments'))
            setAttributeValue(nodeId, "xCustomerServiceComments", None)
            
            logging.debug('have saved the Quality (customer service) comment to History')

            currentTaskName = ''
    


        elif currentTaskName == 'Packaging':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xPackagingComments: %s' %getAttributeValue(nodeId, 'xPackagingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xPackagingComments'))
            setAttributeValue(nodeId, "xPackagingComments", None)
            
            logging.debug('have saved Packaging comments to History')

            currentTaskName = ''


        elif currentTaskName == 'Procurement':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xCorpProcurementComments: %s' %getAttributeValue(nodeId, 'xCorpProcurementComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xCorpProcurementComments'))
            setAttributeValue(nodeId, "xCorpProcurementComments", None)
            
            logging.debug('have saved Corp Procurement comment to History')

            currentTaskName = ''
    

        elif currentTaskName == 'Site' or 'Site Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSiteComments: %s' %getAttributeValue(nodeId, 'xSiteComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSiteComments'))
            setAttributeValue(nodeId, "xSiteComments", None)
            
            logging.debug('have saved Site comment to History')

            currentTaskName = ''

        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved EDM comment to History')

            currentTaskName = ''    

        else:

            logging.debug("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            return False    

        return True    
        
    except Exception, e:
        return False     


def saveFGDeActivateCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)
####### STAGES FOR FG DE ACTIVATE ########   

    try:

        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())
        

        if currentTaskName == 'Marketing Initial Review':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsMarketingGate1: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsMarketingGate1'))
            saveCommentToHistory(nodeId, '<b>Reason:</b> ' + getAttributeValue(nodeId, 'xDeActivateCommentsReason'))
            saveCommentToHistory(nodeId, '<b>Timing:</b> ' + getAttributeValue(nodeId, 'xDeActivateCommentsTiming'))
            saveCommentToHistory(nodeId, '<b>Exit Strategy:</b> ' + getAttributeValue(nodeId, 'xDeActivateCommentsExitStrategy'))
            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsMarketingGate1'))
            setAttributeValue(nodeId, "xDeActivateCommentsMarketingGate1", None)
            
            logging.debug('have saved Marketing Initial Review comment to History')

            currentTaskName = ''


        elif currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsDemand: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsDemand'))
            if getAttributeMultiValueCount(nodeId, ['xCommentHistory','xComment']) == 0:
                saveCommentToHistory(nodeId, '<b>Reason:</b> ' + getAttributeValue(nodeId, 'xDeActivateCommentsReason'))
                saveCommentToHistory(nodeId, '<b>Timing:</b> ' + getAttributeValue(nodeId, 'xDeActivateCommentsTiming'))
                saveCommentToHistory(nodeId, '<b>Exit Strategy:</b> ' + getAttributeValue(nodeId, 'xDeActivateCommentsExitStrategy'))
                
            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsDemand'))
            setAttributeValue(nodeId, "xDeActivateCommentsDemand", None)
            
            logging.debug('have saved the demand comment to History')

            currentTaskName = ''
    

        elif currentTaskName == 'OP Review Planning':
          #OP Review Outsourced

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPROutsourcedPlanning: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedPlanning'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedPlanning'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPROutsourcedPlanning", None)
            
            logging.debug('have saved OP Review Planning comment to History')

            currentTaskName = ''

        elif currentTaskName == 'Supply Chain Planning':  #new stage name, only one is retained to allow current workflows to run IM 58737
            #OP Review Outsourced

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPROutsourcedPlanning: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedPlanning'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedPlanning'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPROutsourcedPlanning", None)
            
            logging.debug('have saved Supply Chain Planning comment to History')

            currentTaskName = ''
   


        elif currentTaskName ==  'OP Review Procurement':
            #OP Review Outsourced            
            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPROutsourcedProcurement: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedProcurement'))


            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedProcurement'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPROutsourcedProcurement", None)
            
            logging.debug('have saved OP Review Procurement comment to History')

            currentTaskName = ''
   
        elif currentTaskName ==  'Corporate Procurement':   #new stage name, only one is retained to allow current workflows to run IM 58737
            #OP Review Outsourced            
            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPROutsourcedProcurement: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedProcurement'))


            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPROutsourcedProcurement'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPROutsourcedProcurement", None)
            
            logging.debug('have saved Corporate Procurement comment to History')

            currentTaskName = ''


        elif currentTaskName == 'OP Review Site':
          # OP Review Insourced 

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPRInsourcedPlanning: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedPlanning'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedPlanning'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPRInsourcedPlanning", None)
            
            logging.debug('have saved OP Review Site comment to History')

            currentTaskName = ''

        elif currentTaskName == 'Site Planning': #new stage name, only one is retained to allow current workflows to run IM 58737
            # OP Review Insourced 

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPRInsourcedPlanning: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedPlanning'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedPlanning'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPRInsourcedPlanning", None)
            
            logging.debug('have saved Site Planning comment to History')

            currentTaskName = ''

   

        elif currentTaskName == 'OP Review Plant Accountant':
          # OP Review Insourced

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPRInsourcedCostAccnt: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedCostAccnt'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedCostAccnt'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPRInsourcedCostAccnt", None)
            
            logging.debug('have saved OP Review Plant Accountant comment to History')

            currentTaskName = ''


        elif currentTaskName == 'Site Finance':  #new stage name, only one is retained to allow current workflows to run IM 58737
            # OP Review Insourced

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsOPRInsourcedCostAccnt: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedCostAccnt'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsOPRInsourcedCostAccnt'))
            setAttributeValue(nodeId, "xDeActivateCommentsOPRInsourcedCostAccnt", None)
            
            logging.debug('have saved Site Finance  comment to History')

            currentTaskName = ''
       

        elif currentTaskName == 'Marketing Strategy Review':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsMarketingGate2: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsMarketingGate2'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsMarketingGate2'))
            setAttributeValue(nodeId, "xDeActivateCommentsMarketingGate2", None)
            
            logging.debug('have saved Marketing Strategy Review comment to History')

            currentTaskName = ''
       

        elif currentTaskName == 'Divisional Finance Controller':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsDivFinController: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsDivFinController'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsDivFinController'))
            setAttributeValue(nodeId, "xDeActivateCommentsDivFinController", None)
            
            logging.debug('have saved Divisional Finance Controller comment to History')

            currentTaskName = ''
   

        elif currentTaskName == 'National Sales Manager':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsNatSalesMgr: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsNatSalesMgr'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsNatSalesMgr'))
            setAttributeValue(nodeId, "xDeActivateCommentsNatSalesMgr", None)
            
            logging.debug('have saved National Sales Manager comment to History')

            currentTaskName = ''
       

        elif currentTaskName == 'Marketing Manager':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsMarketingMgr: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsMarketingMgr'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsMarketingMgr'))
            setAttributeValue(nodeId, "xDeActivateCommentsMarketingMgr", None)
            
            logging.debug('have saved Marketing Manager comment to History')

            currentTaskName = ''
           

        elif currentTaskName == 'Manufacturing/Procurement Manager':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsManufOrProcureMgr: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsManufOrProcureMgr'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsManufOrProcureMgr'))
            setAttributeValue(nodeId, "xDeActivateCommentsManufOrProcureMgr", None)
            
            logging.debug('have saved Manufacturing/Procurement Manager comment to History')

            currentTaskName = ''
    

        elif currentTaskName == 'Marketing Approval Review':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeActivateCommentsMarketingApproval: %s' %getAttributeValue(nodeId, 'xDeActivateCommentsMarketingApproval'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeActivateCommentsMarketingApproval'))
            setAttributeValue(nodeId, "xDeActivateCommentsMarketingApproval", None)
            
            logging.debug('have saved Marketing Approval Review comment to History')

            currentTaskName = ''

       


        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved EDM comment to History')

            currentTaskName = ''  


        else:

            logging.debug("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############" )
            return False

        return True    

    except Exception, e:
        raise Exception('Error saving comments for FG De Activate')     
        return False



def saveMarketingPlannedToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)
    try:
        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())

        if currentTaskName == 'Initiator Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xMarketingComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the Marketing comment to History')

            currentTaskName = ''

        elif currentTaskName == 'Customer Marketing':
        
            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xMarketingComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the Customer Marketing comment to History')

            currentTaskName = ''


        elif currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDemandComments: %s' %getAttributeValue(nodeId, 'xDemandComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDemandComments'))
            setAttributeValue(nodeId, "xDemandComments", None)
            
            logging.debug('have saved the Demand comment to History')

            currentTaskName = ''

        elif currentTaskName == 'SC Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSupplyChainFinanceComments: %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the SC Finance comment to History')

            currentTaskName = ''    

        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the EDM comment to History')

            currentTaskName = ''    

        
        elif currentTaskName == 'Site Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSiteComments: %s' %getAttributeValue(nodeId, 'xSiteComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSiteComments'))
            setAttributeValue(nodeId, "xSiteComments", None)
            
            logging.debug('have saved the Site Finance comment to History')

            currentTaskName = ''    

        elif currentTaskName == 'Group Procurement':     

            logging.debug('we are doing nothing as from the workflow it doesnt look like Group procurement has a tab')

        elif currentTaskName == 'Customer Marketing':    

            logging.debug('we are doing nothing as from the workflow it doesnt look like Group procurement has a tab')

        else:

            logging.debug("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            return False

        return True    

    except Exception, e:
        raise Exception('Error saving comments for Marketing Planned')     
        return False

def saveFGActiveCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)
    try:
        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())

        if currentTaskName == 'Initiator Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Initiator Marketing: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the Initiator Marketing comment to History')

            currentTaskName = ''

        elif currentTaskName == 'Customer Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Customer Marketing: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the Customer Marketing comment to History')

            currentTaskName = ''                


        elif currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Demand %s' %getAttributeValue(nodeId, 'xDemandComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDemandComments'))
            setAttributeValue(nodeId, "xDemandComments", None)
            
            logging.debug('have saved the Demand comment to History')

            currentTaskName = ''                

        elif currentTaskName == 'Packaging':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Packaging %s' %getAttributeValue(nodeId, 'xPackagingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xPackagingComments'))
            setAttributeValue(nodeId, "xPackagingComments", None)
            
            logging.debug('have saved the Packaging comment to History')

            currentTaskName = ''                    

        elif currentTaskName == 'SFA Check Description':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SFA Check Description %s' %getAttributeValue(nodeId, 'xSalesForceAutomationComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSalesForceAutomationComments'))
            setAttributeValue(nodeId, "xSalesForceAutomationComments", None)
            
            logging.debug('have saved the SFA Check Description comment to History')

            currentTaskName = ''   

       
        elif currentTaskName == 'SFA Description':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SFA Check Description %s' %getAttributeValue(nodeId, 'xSalesForceAutomationComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSalesForceAutomationComments'))
            setAttributeValue(nodeId, "xSalesForceAutomationComments", None)
            
            logging.debug('have saved the SFA CDescription comment to History')

            currentTaskName = '' 
            
        elif currentTaskName in ['Developer', 'Product Developer Check Spec']:

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Developer %s' %getAttributeValue(nodeId, 'xDeveloperComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeveloperComments'))
            setAttributeValue(nodeId, "xDeveloperComments", None)
            
            logging.debug('have saved the Developer comment to History')

            currentTaskName = '' 
            
        elif currentTaskName == 'SCF':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SC Finance %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the SCF comment to History')

            currentTaskName = ''    

        elif currentTaskName == 'Cust Service Check':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Cust Service Check %s' %getAttributeValue(nodeId, 'xCustomerServiceComments'))
            

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xCustomerServiceComments'))
            setAttributeValue(nodeId, "xCustomerServiceComments", None)
            
            logging.debug('have saved the Cust Service Check comment to History')

            currentTaskName = ''    
            

        elif currentTaskName in ['Review Specifications', 'Product Developer Check Spec']:
            #deployment & review Data has been changed to 'Deplyoment SCP COde Check as per IM58737 16/09' 

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Review Specifications %s' %getAttributeValue(nodeId, 'xDeveloperComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeveloperComments'))
            setAttributeValue(nodeId, "xDeveloperComments", None)

            if not isNull(getAttributeValue(nodeId, 'xFormOverrideComments')):
                overrideComment = "<b> Override Comment: </b> %s" %getAttributeValue(nodeId, 'xFormOverrideComments')
                saveCommentToHistory(nodeId, overrideComment)
                #setAttributeValue(nodeId, "xFormOverrideComments", None)


            logging.debug('have saved the Review Specifications comment to History')

            currentTaskName = ''    
            

        elif currentTaskName in ['Review Data', 'Deployment SCP Code Check']:
            #deployment & review Data has been changed to 'Deplyoment SCP COde Check as per IM58737 16/09' 


            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Review Data %s' %getAttributeValue(nodeId, 'xDeploymentComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeploymentComments'))
            setAttributeValue(nodeId, "xDeploymentComments", None)
            
            logging.debug('have saved the Review Data comment to History')

            currentTaskName = ''     


        elif currentTaskName == 'SC Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SC Finance %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the SCF comment to History')

            currentTaskName = ''    


        elif currentTaskName == 'Group Procurement':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Group Procurement %s' %getAttributeValue(nodeId, 'xCorpProcurementComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xCorpProcurementComments'))
            setAttributeValue(nodeId, "xCorpProcurementComments", None)
     
            
            logging.debug('have saved the Site Finance comment to History')

            currentTaskName = ''  

        elif currentTaskName == 'Site Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Site Finance %s' %getAttributeValue(nodeId, 'xSiteComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSiteComments'))
            setAttributeValue(nodeId, "xSiteComments", None)
            
            logging.debug('have saved the Site Finance comment to History')

            currentTaskName = ''  

        elif currentTaskName == 'EDM':

            'Comments Node is: %s' %nodeId
            logging.debug('EDM %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the EDM comment to History')

            currentTaskName = ''  

        
        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            return False

        return True    

    except Exception, e:
        raise Exception('Error saving comments for FG De Activate')     
        return False                                     




def saveFGDrOActiveCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)
    try:

        ####### STAGES FOR FG DR O ACTIVE ########  

        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())

        if currentTaskName == 'DrO Initiator Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xMarketingComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the Marketing comment to History')

            currentTaskName = ''

        elif currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDemandComments: %s' %getAttributeValue(nodeId, 'xDemandComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDemandComments'))
            setAttributeValue(nodeId, "xDemandComments", None)
            
            logging.debug('have saved EDM comment to History')

            currentTaskName = ''
   


        elif currentTaskName == 'Packaging':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xPackagingComments: %s' %getAttributeValue(nodeId, 'xPackagingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xPackagingComments'))
            setAttributeValue(nodeId, "xPackagingComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = '' 



        elif currentTaskName == 'SFA Description':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SFA Description Commments: %s' %getAttributeValue(nodeId, 'xSalesForceAutomationComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSalesForceAutomationComments'))
            setAttributeValue(nodeId, "xSalesForceAutomationComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''
   

        elif currentTaskName in ['Developer','Product Developer Check Spec']:

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDeveloperComments: %s' %getAttributeValue(nodeId, 'xDeveloperComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeveloperComments'))
            setAttributeValue(nodeId, "xDeveloperComments", None)
            
            if not isNull(getAttributeValue(nodeId, 'xFormOverrideComments')):
                overrideComment = "<b> Override Comment: </b> %s" %getAttributeValue(nodeId, 'xFormOverrideComments')
                saveCommentToHistory(nodeId, overrideComment)
                #setAttributeValue(nodeId, "xFormOverrideComments", None)
            

            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''


        elif currentTaskName == 'SC Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSupplyChainFinanceComments: %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''   

        elif currentTaskName == 'Dr O Sign Off':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDrOCommentsComments: %s' %getAttributeValue(nodeId, 'xDrOComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDrOComments'))
            setAttributeValue(nodeId, "xDrOComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''      


        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''

        elif currentTaskName == 'Site' or 'Site Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSiteComments: %s' %getAttributeValue(nodeId, 'xSiteComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSiteComments'))
            setAttributeValue(nodeId, "xSiteComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            return False

        
        return True    
        
    except Exception, e:
        raise Exception('Error saving comments for FG DR O Active')     
        return False
  

def saveFGCreatePlannedCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)
    try:

        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())


        if currentTaskName == 'Initiator Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xMarketingComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''

            return True

        if currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDemandComments: %s' %getAttributeValue(nodeId, 'xDemandComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDemandComments'))
            setAttributeValue(nodeId, "xDemandComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True

        if currentTaskName == 'SC Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSupplyChainFinanceComments: %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''        

            return True
        
        if currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True

    
        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            logging.error('############## if this is erroring out on Site Finance or Group Procurement ##############')
            logging.error('############## it is due to the stages not been added to the flow for request changes just yet ############## ')
            return False
        



    except Exception, e:
        raise Exception('Error saving comments for FG Create Planned Comments')     
        return False    



def saveFGDeAddSourceCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)


    try:

        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())


        if currentTaskName == 'Site':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SiteComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True

        elif currentTaskName in ['Product Developer', 'Product Developer Check Spec']:
            #deployment & review Data has been changed to 'Deplyoment SCP COde Check as per IM58737 16/09 also Review Specifications to Product Developer Check Spec'  

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('Developer %s' %getAttributeValue(nodeId, 'xDeveloperComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDeveloperComments'))
            setAttributeValue(nodeId, "xDeveloperComments", None)

            if not isNull(getAttributeValue(nodeId, 'xFormOverrideComments')):
                overrideComment = "<b> Override Comment: </b> %s" %getAttributeValue(nodeId, 'xFormOverrideComments')
                saveCommentToHistory(nodeId, overrideComment)
                #setAttributeValue(nodeId, "xFormOverrideComments", None)
            
            logging.debug('have saved the Developer comment to History')

            currentTaskName = '' 

            return True



        elif currentTaskName == 'Supplier':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSupplierComments: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''        

            return True

        elif currentTaskName == 'Site Review':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xSiteComments : %s' %getAttributeValue(nodeId, 'xSiteComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSiteComments'))
            setAttributeValue(nodeId, "xSiteComments", None)

            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''        

            return True 

        elif currentTaskName == 'EDM':

            'Comments Node is: %s' %nodeId
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True       
    
        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            logging.error('############## it is due to the stages not been added to the flow for request changes just yet ############## ')
            return False
        

        
    except Exception, e:
        raise Exception('Error saving comments for FG Add To Branch/Source Comments')     
        return False            

def saveFGSFTActiveCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)

    try:

        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())


        if currentTaskName == 'SFT Admin':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SFT Admin: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)
            
            if not isNull(getAttributeValue(nodeId, 'xFormOverrideComments')):
                overrideComment = "<b> Override Comment: </b> %s" %getAttributeValue(nodeId, 'xFormOverrideComments')
                saveCommentToHistory(nodeId, overrideComment)
                #setAttributeValue(nodeId, "xFormOverrideComments", None)

            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True

        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True       
    
        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            logging.error('############## it is due to the stages not been added to the flow for request changes just yet ##############')
            return False

        
    except Exception, e:
        raise Exception('Error saving comments for FG Add To Branch/Source Comments')     
        return False                    

def saveFGSFTChangeCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)


    try:

        
        logging.debug('### Task name passed: %s' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())


        if currentTaskName == 'SFT Admin':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('SFT Admin: %s' %getAttributeValue(nodeId, 'xRequestorComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xRequestorComments'))
            setAttributeValue(nodeId, "xRequestorComments", None)
            
            if not isNull(getAttributeValue(nodeId, 'xFormOverrideComments')):
                overrideComment = "<b> Override Comment: </b> %s" %getAttributeValue(nodeId, 'xFormOverrideComments')
                saveCommentToHistory(nodeId, overrideComment)
                #setAttributeValue(nodeId, "xFormOverrideComments", None)

            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True

        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True       
    
        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            logging.error('############## it is due to the stages not been added to the flow for request changes just yet ##############')
            return False

        
    except Exception, e:
        raise Exception('Error saving comments for FG Add To Branch/Source Comments')     
        return False  


def saveFGDrOPlannedCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)


    try:
        logging.debug('### Task name passed: *%s*' %currentTaskName)
        logging.debug('### Get Current Task name %s' %getCurrentTaskName())


        if currentTaskName == 'DrO Initiator Marketing':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('DrO Initiator Marketing: %s' %getAttributeValue(nodeId, 'xMarketingComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xMarketingComments'))
            setAttributeValue(nodeId, "xMarketingComments", None)

            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True


        elif currentTaskName == 'Demand':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xDemandComments: %s' %getAttributeValue(nodeId, 'xDemandComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xDemandComments'))
            setAttributeValue(nodeId, "xDemandComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True    

        elif currentTaskName == 'EDM':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xEDMComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xEDMComments'))
            setAttributeValue(nodeId, "xEDMComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True 
            
        elif currentTaskName == 'SC Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSupplyChainFinanceComments'))
            setAttributeValue(nodeId, "xSupplyChainFinanceComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True   
            
        elif currentTaskName == 'Site Finance':

            logging.debug('Comments Node is: %s' %nodeId)
            logging.debug('xEDMComments: %s' %getAttributeValue(nodeId, 'xSiteComments'))

            saveCommentToHistory(nodeId, getAttributeValue(nodeId, 'xSiteComments'))
            setAttributeValue(nodeId, "xSiteComments", None)
            
            logging.debug('have saved the %s comment to History' %currentTaskName)

            currentTaskName = ''    

            return True   
    
        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            logging.error('############## it is due to the stages not been added to the flow for request changes just yet ##############')
            return False

        
    except Exception, e:
        raise Exception('Error saving comments for FG Add To Branch/Source Comments')     
        return False    



def saveESCreateCommentToHistory(nodeId, currentTaskName):
    logging.info("running FG Save Comment To History.%s" %sys._getframe().f_code.co_name)

    try:
        if currentTaskName == "Initiator":

            saveCommentToHistory(nodeId,getAttributeValue(nodeId, "xRequestorComments"))
            setAttributeValue(nodeId, "xRequestorComments", None)

            currentTaskName = ''
            return True   

        elif currentTaskName == "Approver":

            saveCommentToHistory(nodeId,getAttributeValue(nodeId, "xRequestorComments"))
            setAttributeValue(nodeId, "xRequestorComments", None)

            currentTaskName = ''
            return True   

        elif currentTaskName == "Reviewer":

            saveCommentToHistory(nodeId,getAttributeValue(nodeId, "xRequestorComments"))
            setAttributeValue(nodeId, "xRequestorComments", None)            

            currentTaskName = ''
            return True   

        elif currentTaskName == "EDM":

            saveCommentToHistory(nodeId,getAttributeValue(nodeId, "xRequestorComments"))
            setAttributeValue(nodeId, "xRequestorComments", None)

            currentTaskName = ''
            return True   

        else:

            logging.error("##############  CURRENT TASK NAME DOES NOT EXIST!!!  ##############")
            logging.error('############## it is due to the stages not been added to the flow for request changes just yet ##############')
            return False      


    except Exception, e:
        raise e


logging.info("Have Run FG Save Comment To History")