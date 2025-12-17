##############################
#
#Sends email to requestor 
##############################

#Get user information 

import getpass
import sys, traceback
exec(getEditRuleWithName('xFramework.Model'), globals())

nodeId = getCurrentNodeId()

print "****STARTING CANCEL WORKFLOW SEND EMAIL*****"


#get NPI values 
NPIname = getAttributeValue(nodeId,'xNPIProjectName')
if NPIname == None:
    NPIname = 'N/A No NPI Name'
NPInumber = getAttributeValue(nodeId,'xNPIProjectIdentifier')
if NPInumber == None:
    NPInumber = 'N/A No NPI Number'
else:
    NPInumber = int(NPInumber)


print 'NPI Name: %s' %NPIname
print 'NPI Number: %s' %NPInumber


#convert item type RM WIP PK

itemType = ""

if getAttributeValue(nodeId,'xItemType') == "RM" :
    itemType = "Raw Material"

elif getAttributeValue(nodeId,'xItemType') == "WIP":
    itemType = 'WIP'

elif getAttributeValue(nodeId,'xItemType') == "PK":
    itemType = 'Packaging'


#build the email

#As per IM48326 all email edit rules will point to the following locations  
emailRecipients = ['richard.corbet@simplot.com.au','darren.jewell@simplot.com.au','testCH@simplot.com.au']
#emailRecipients = [getAttributeValue(nodeId,['xRequestor','xPartyEmail']), 'EDM@simplot.com.au']
#emailRecipients = ['lucas.jacob@simplot.com.au','richard.corbet@simplot.com.au']

print "Email will be sent to: %s" %emailRecipients

emailSubject =  'REQUEST CANCELLED: %s Item: %s - PIM no.%s, has been cancelled' %(getAttributeValue(nodeId,'xItemType'), getAttributeValue(nodeId,'xItemDescription'),getAttributeValue(nodeId,'xItemIdentifier'))
emailBody = '<html><head><style type="text/css">' 
emailBody +=      '<!--'
emailBody +=       ' .templateimage { background-color: #CBDAFF }' 
emailBody +=       ' .workflowvariabletype { vertical-align: super; font-style: italic; background-color: #CBDAFF; font-size: 0.7em }' 
emailBody +=       ' .mercuryscript { background-color: #c0c0c0 }'
emailBody +=       ' .workflowvariable { background-color: #CBDAFF }' 
emailBody +=      '-->' 
emailBody +=      '</style>' 
emailBody +=      '</head>'
emailBody +=      '<body>' 
emailBody +=      '<font face="Calibri">Dear '
emailBody +=      '<span class="workflowvariable">%s</span>' %getAttributeValue(nodeId, ["xRequestor", "xPartyFirstName"]) 
emailBody +=      ',<br><br>'
emailBody +=      'The below '
emailBody +=      '<span class="workflowvariable">%s</span>' %itemType     
emailBody +=      ' item request has been cancelled.'
emailBody +=      '<br><br>'
emailBody +=      '<b>PIM Item No:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %getAttributeValue(nodeId,'xItemIdentifier')
emailBody +=      '<br><b>Branch:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %getAttributeValue(nodeId,'xBranchName')
emailBody +=      '<br><br>'
emailBody +=      '<br><b>Item No:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %getAttributeValue(nodeId,'xItemIdentifier')
emailBody +=      '<br><b>Description:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %getAttributeValue(nodeId,'xItemDescription') 
emailBody +=      '<br><br>'
emailBody +=      '<br><b>NPI Project Name:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %NPIname
emailBody +=      '<br><b>NPI Project Number:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %NPInumber
emailBody +=      '<br><br>'
emailBody +=      '<br><b>Please review the cancle comments:</b>'
emailBody +=      '<span class="workflowvariable">%s</span>' %getAttributeValue(nodeId,'xFormRequestReviewReasonName')
emailBody +=      '</body>'
emailBody +=      '</html>'

print emailSubject
print emailBody

userId =   getUserIdForUserName('system')
print "UserID: %s " %userId

sendEmailAndGenerateTextContentAttachments(userId, emailRecipients, emailSubject, emailBody, [], [])
#sendEmailAndGenerateTextContentAttachments(CHLJACOB, 'lucas.jacob@simplot.com.au', 'test', 'test2', [], [])

print "****FINISHING CANCEL WORKFLOW SEND EMAIL*****"


