import sys, traceback

def save2MDM(nodeId):
    try:
        itemID = getAttributeValue(nodeId, 'xItemIdentifier')
        itemCode = getAttributeValue(nodeId, 'xItemCode')
        itemSourceType = getAttributeValue(nodeId, 'xItemSourceType')
        
        #Search for existing item
        orgId = getCurrentOrganisationId()
        persId = getOrgPerspectiveByName('xItem (Maintenance)', orgId)
        dataType = getDataNodeTypeIdByName('xItem')
        searchAttr = getAttributeId('xItemIdentifier')
        itemNodeId = searchForNodes(dataType, [searchAttr], None, [itemID], [nodeLibrary.OPER_EQUALS], [persId], orgId)
       	         
        # If xItemNode is not found, do nothing
        if itemNodeId == None or len(itemNodeId) == 0:
            print 'Item node with ID=%s was not found!' %(itemNodeId)
        else:
            # Try to set item code for the existing record		
            print 'Set item code = %s for node ID: %s' %(itemCode, getAttributeValue(itemNodeId[0],'xItemIdentifier'))
            setAttributeValue(itemNodeId[0], 'xItemCode', itemCode)
            findNode(itemNodeId[0]).store()
  
        # Find related branch item
        xItemBranches = getRelatedNodes(itemNodeId[0], 'xItem - xItemBranch (used at)', orgId)
        if xItemBranches == None or len(xItemBranches) == 0: # Related branch records not found    
            print 'Related branch node was NOT found'
        else:
            print 'Found related branch(es): '
            for xItemBranch in xItemBranches:		   
                branchCode = getAttributeValue(xItemBranch, 'xBranchCode')
                print "-> BranchID: %s, BranchCode: %s" %(getAttributeValue(xItemBranch, 'xItemBranchIdentifier'), branchCode)
                if branchCode == '0':
                    print 'Corporate branch'	
                    print 'Item code (Branch) before set: %s' %(getAttributeValue(xItemBranch, 'xItemCode'))
                    setAttributeValue(xItemBranch, 'xItemCode', itemCode) 
                    findNode(xItemBranch).store()                    
                    print 'Item code (Branch) after set: %s' %(getAttributeValue(xItemBranch, 'xItemCode'))
                
                    if itemSourceType == 'M':
                        #Update outer
                        outerBranches = getRelatedNodes(xItemBranch, 'xItemBranch - xItemBranch (is sourced by)', orgId)
                        if outerBranches == None or len(outerBranches) == 0:
                            print "Outer branch node was NOT found"
                        else:   
                            print 'Found related outer branch(es)'
                            for outerBranch in outerBranches:
                                outerBranchCode = getAttributeValue(outerBranch, 'xBranchCode')
                                print ".. Consumer Branch ID: %s, branch code: %s" %(getAttributeValue(outerBranch, 'xItemBranchIdentifier'), outerBranchCode)
                                print 'Item code before set: %s' %(getAttributeValue(outerBranch, 'xItemCode'))
                                setAttributeValue(outerBranch, 'xItemCode', itemCode)
                                findNode(outerBranch).store()
                                print 'Item code after set: %s' %(getAttributeValue(outerBranch, 'xItemCode'))
                                
                        #Update structure
                        itemStructures = getRelatedNodes(xItemBranch, 'xItemBranch - xItemStructure (used in)', orgId)
                        if itemStructures == None or len(itemStructures) == 0:
                            print 'Item structure was NOT found'
                        else:
                            print 'Found related item structure(s)'
                            for itemStructure in itemStructures:
                                print ".... StructureID: %s" %(getAttributeValue(itemStructure, 'xItemStructureIdentifier'))  
                                setAttributeValue(itemStructure, 'xParentItemCode', itemCode)
                                setAttributeValue(itemStructure, 'xChildItemCode', itemCode)          
                                findNode(itemStructure).store()
    except:					        
        print 'Error saving item data'
        traceback.print_exc()


try:
    #Save to MDM
    if not isAttributeInError(getCurrentNodeId(), 'xItemCode'):
        print '*** no error on xItemCode - saving value to DB'
        save2MDM(getCurrentNodeId())
    else:
        print '*** xItemCode is in error - will not save value'
except:
    print 'PROBLEM running [FG Save Item Data]'		  
    traceback.print_exc()
    pass