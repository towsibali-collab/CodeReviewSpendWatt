#################################
#Email Kick off Rule for 
#
#Create Planned Finished Good
#
#################################


exec(getEditRuleWithName('FGSendEmail'), globals())

nodeId = getCurrentNodeId()

print "NodeId for Email Kick Off Rule is: %s" %nodeId
print "About to send Create Email"

sendsendFGChange(nodeId)

print "Have sent Change Email"