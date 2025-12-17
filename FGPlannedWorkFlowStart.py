#######################################################################################################################################################################
# Trigger FG Planned Macro Rule 
# for the macro 'FG Planned Create Workflow'
#######################################################################################################################################################################
import sys,logging,traceback

from java.util import Date
from java.text import SimpleDateFormat
#from com.innovit.imercury.server.util import MercuryConfigTypes

    
principalsPersName = "xItem (Maintenance)"

FORM_NAME = 'FG_PlannedWF_Start'
ATTR_SET_NAME = 'xFGFormPlanned'
DATA_TYPE_NAME = 'xProcess'
WORKFLOW_NAME = 'FG Create Planned'

exec(getEditRuleWithName('xFormFunctions'), globals())
exec(getEditRuleWithName('FGSendEmail'), globals())
exec(getEditRuleWithName('Constants_and_Functions'), globals())
exec(getEditRuleWithName('xFramework.Model'), globals())
exec(getEditRuleWithName('xSaveFunctions'), globals())
exec(getEditRuleWithName('xNPIStageGateTeamMembers'), globals())


def debugTime(msg=''):
    logging.info("Have Run FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)
    logging.debug('debugTime %s: %s' % (SimpleDateFormat('HH.mm.ss.SSS').format(Date()), msg))
    logging.info("Have Run FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)

def saveData(nodeId):
    logging.info("Running FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)
    # save item data & kick off workflow 
    
    try:

        # 01 create temporary node
        attrIds = []

        searchTable = getFormAccessor().findComponent('Search Table21')
        selectedItemId = searchTable.getSelectedNodeIds()[0]

        tempNodeId = getFinishedGood(selectedItemId)
        
        setFGDefaults(tempNodeId)
        
        # set primary source flag
        setAttributeValue(tempNodeId, 'xFormIsPrimarySource', True)

        logging.debug('*** get xProcess details')
        # need to create process node
        processNodeId = saveFGxProcess(nodeId, 'xFGGeneric to xProcess')
        
        # set process specific details
        setAttributeValue(processNodeId, 'xProcessType', 'FGPlanned')
        setAttributeValue(processNodeId, 'xProcessState', 'A')
        setAttributeValue(processNodeId, 'xProcessStartDate', Date().getTime())
        setAttributeValue(processNodeId, 'xFormNextWorkflowTransition' , 'Initiator Marketing')
        
        # need to save the requester details to the temp node. xProcess Map
        idList = runConversion('xProcess to FG Workflow', processNodeId, tempNodeId)

        if idList == None:
            logging.debug('*** ERROR mapping requester details failed')
            raise Exception('ERROR mapping requester details failed')
        else:
            attrIds += idList
            
            # item to process reln
            reln = createRelationship(processNodeId, selectedItemId, 'xProcess - xItem (belongs to)')
            if reln == None:
                raise Exception('ERROR unable to create xProcess to xItem reln')

        # IM11962 - Fix to Set the Cartons Per Layer (xFormOuterUnitsPerPalletLayer) and Layers Per Pallet (xLayersPerPallet)

        #print attributeids
        logging.debug('*** Attribute IDs = %s' %attrIds)

        logging.debug('*** The Attribute ID for Cartons Per Layer (xFormOuterUnitsPerPalletLayer) is %s' %getAttributeId('xFormOuterUnitsPerPalletLayer'))   

        logging.debug('*** The Attribute ID for Layers Per Pallet (xLayersPerPallet) is %s' %getAttributeId('xLayersPerPallet'))

        # End Print
        
        # get all attribute Id's
        logging.debug('*** Attribute Set = %s' %'xFGFormActiveWFEDM')
        attrList = OntologyAttributes('xFGFormActiveWFEDM')
    
        logging.debug('*** getting non composite attributes')
        attrObjs = attrList.getNonCompositeAttributes()
    
        logging.debug('*** getting composite parent attrs')
        parentAttrs = attrList.getCompositeParentAttributes()
    
        for PA in parentAttrs:
            logging.debug('*** parent attribute = %s' %PA)
            attrObjs += attrList.getCompositeChildAttributes(PA)
    
        
        for a in attrObjs:
            logging.debug('*** getting ID for attribute "%s"...' %getAttributeName(a.id))
            attrIds.append(a.id)                

        
        # set item state for workflow to 'B' Pending Active
        setAttributeValue(tempNodeId, 'xItemState','B')
        
        setNPIProjectTeamMembers(tempNodeId, getAttributeValue(tempNodeId, 'xNPIProjectIdentifier'))
        logging.debug('@@@ NPI Project Leader = %s' % getAttributeValue(tempNodeId, 'xNPIProjectLeaderEmail'))
        logging.debug('@@@ NPI Project Developer = %s' % getAttributeValue(tempNodeId, 'xNPIProjectDeveloperEmail'))
        logging.debug('@@@ NPI Project Culinary = %s' % getAttributeValue(tempNodeId, 'xNPIProjectCulinaryResourceEmail'))
        logging.debug('@@@ NPI Project Packaging = %s' % getAttributeValue(tempNodeId, 'xNPIProjectPackagingDeveloperEmail'))
        logging.debug('@@@ NPI Project Procurement = %s' % getAttributeValue(tempNodeId, 'xNPIProjectProcurementResourceEmail'))

        #set the next actor in the workflow
        #setAttributeValue(tempNodeId, 'xFormNextWorkflowTransition' , 'Initiator')
        
        #generating new item desc IM58737 1/10/2014 LJ
        myInboxDesc(tempNodeId)

        workflowResult = startWorkflow(WORKFLOW_NAME, tempNodeId, attrIds, false, "system")

        logging.debug("this is our next stage: %s" %getAttributeValue(tempNodeId, 'xFormNextWorkflowTransition'))
        logging.debug("WORKFLOW_NAME %s" %WORKFLOW_NAME)
        logging.debug('tempNodeId %s' %tempNodeId)
        logging.debug('attrIds %s' %attrIds)

        #print ''


        if workflowResult:
            # check item out and send email.
            setAttributeValue(selectedItemId, ['xCheckedOut','xCheckedOutType'], 'P')
            setAttributeValue(selectedItemId, ['xCheckedOut','xCheckedOutBy'], getAttributeValue(processNodeId, 'xProcessIdentifier'))
            setAttributeValue(selectedItemId, ['xCheckedOut','xCheckedOutDate'], Date().getTime())
            sendEmail(tempNodeId)
            forceSave(true)

        else:
            logging.debug('*** ERROR failed starting workflow')
            showErrorDialog('ERROR failed starting workflow - Create Planned Finished Good')
            raise Exception('ERROR failed starting workflow')

        logging.info("Have Run FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)

    except Exception, e:
        raise e

def sendEmail(tempNodeId):
    logging.info("running FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)
    #exec(getEditRuleWithName('EMAIL RULE TO BE MADE'), globals)
    #print "running Send Email"
    sendCreateEmail(tempNodeId)
    #print '111111'
    #getMercuryTemplateByName(getCurrentOrganisationCode(), 'FGPlannedComplete')
    logging.info("have run FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)

#4 - create and cancel functions
def performCreate():
    logging.info("Running FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)
    #print '*** Perform Create Called'

    try:
                   
        ok = true

        searchTable = getFormAccessor().findComponent('Search Table21')
        selectedItemIds = searchTable.getSelectedNodeIds()
        debugTime(3)
        if isNull(getAttributeValue(nodeId, ["xRequestor", "xPartyAccountName"])):
            showErrorDialog("Error: Unable to find your account name. Please report this error to the service desk.")
            ok = false
        elif len(selectedItemIds) <> 1:
            showErrorDialog("Error: Must select one planned item to pass to the workflow.")
            ok = false
        elif len(selectedItemIds) == 1:
            # check if planned item is already checked out by a user or workflow
            if(isNull(getAttributeValue(selectedItemIds[0],['xCheckedOut','xCheckedOutType']))):
                ok = true
            else:
                if(getAttributeValue(selectedItemIds[0],['xCheckedOut','xCheckedOutType']) == "U"):
                    showInfoDialog("Error: The selected planned item is already checked out for editing by " + getAttributeValue(selectedItemIds[0],['xCheckedOut','xCheckedOutBy']))
                else:
                    showInfoDialog("Error: The selected planned item is already checked by another workflow process. Process ID = " + getAttributeValue(selectedItemIds[0],['xCheckedOut','xCheckedOutBy']))
                
                ok = false

        debugTime(4)
        if ok:
            # save etc
            try:
                snapshot = createBORPSnapshot()
                saveData(nodeId)
                debugTime(5)

            except Exception, e:
                logging.error('*** STARTING WORKFLOW FAILED ***')
                logging.debug(e)
                ok = false
                revertToBORPSnapshot(snapshot)
        debugTime(6)
        return ok    
     
        logging.info("Have Run FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)

    except Exception, e:
        raise e 
        return False
        
def performCancel():
    logging.info("Running FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)
    #print 'perform cancel called'
    #showErrorDialog('PEFORM CANCEL CALLED')
    #clear attributes ?
    #setTransitionState(False)
    return True
    logging.info("Have Run FGPlannedWorkFlowStart.%s" %sys._getframe().f_code.co_name)

#######################################################################################################################################################################
logging.info("#### Running FG Planned work Flow Start Macro Rule ####")

try:
   
    #bring in external edit rules 

    orgId = getCurrentOrganisationId()
    nodeId = createTemporaryNode(orgId, 'xProcess')

    logging.debug("orgID %s" %orgId)
    logging.debug('nodeId %s' %nodeId)
    

    # Get User Record and Populate onto Form
    try:
        getRequesterDetails(nodeId)
        logging.debug("running RequestorDetails")

    except Exception, e:
        logging.error("Error getting Requestor details")

        showErrorDialogWithTitle('Unable to get requestor details...', 'There was an error getting the required user details, please try again.\nIf this issue persists contact the service desk on x3100.')

        raise userDetailsException('Error: Unable to get requestor details')


    #5 - show form
    result = showFormDialog(getOntologyId(ATTR_SET_NAME), getFormIdByName(FORM_NAME), getDataNodeTypeIdByName(DATA_TYPE_NAME), nodeId, performCreate, "Create", performCancel, "Cancel", "Finished Good - Create Planned Item", 1100, 800)

    # 6 - form result
    if result == 1: # successfull validation, now save data to DB
        
        logging.info("*** FG Planned workflow started successfully.")


    else: # cancel selected
        logging.debug('*** CANCELLED: Finished Good - Create Planned Item')
        logging.debug("running show form dialog %s" %result)

    logging.info("#### Have Run FG Planned work Flow Start Macro Rule ####")

except Exception, e:
    logging.debug(e)

#######################################################################################################################################################################