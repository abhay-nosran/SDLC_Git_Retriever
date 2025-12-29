from utils.cloneRepo import cloneRepo
from utils import getHashes
from dispatcher import dispatch_git_object
from state import visitedCommitHash , nodes ,adjacencyList
from graphPrint import print_graph
from createGraph import persist_graph_to_neo4j
url = input("Enter the url of git repo : ") 
# clone that repo inside ./git/ folder 

cloneRepo(url) 
print("Repo is Cloned successfully")

projectName = "SDLC_NEXUS"

# get the remote hashes 
branchTipsCommitsHashes = getHashes.get_origin_remote_hashes()

print(branchTipsCommitsHashes)

for branchTipCommitHash in branchTipsCommitsHashes :
    if branchTipCommitHash in visitedCommitHash : # do not parse the commit if it is already parsed
        continue 
    
    dispatch_git_object(branchTipCommitHash)
    visitedCommitHash.add(branchTipCommitHash)
     
print("we are done") 

# print_graph(nodes,adjacencyList)

persist_graph_to_neo4j(nodes,adjacencyList)

print("graph persisted in neo4j")


