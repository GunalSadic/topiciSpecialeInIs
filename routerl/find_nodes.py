import os
import sys

# Ensure SUMO_HOME is set
if 'SUMO_HOME' in os.environ:
    tools = os.path.join(os.environ['SUMO_HOME'], 'tools')
    sys.path.append(tools)
else:
    sys.exit("please declare environment variable 'SUMO_HOME'")

import sumolib

# Path to your network file
net_file = "/routeRL/RouteRL/routerl/networks/bucharest/bucharest.net.xml" 

if not os.path.exists(net_file):
    print(f"Error: Could not find {net_file}")
    print("Please update 'net_file' in the script to point to your .net.xml file.")
    sys.exit()

print(f"Loading network: {net_file} ...")
net = sumolib.net.readNet(net_file)

# The Edge IDs you currently have in your JSON
bad_origins = ["236194081#0", "85318450#2"]
bad_destinations = ["894313713#0", "224757630"]

print("\n--- REPLACEMENT DATA FOR YOUR JSON ---")

print("\nFor 'origins':")
for edge_id in bad_origins:
    if net.hasEdge(edge_id):
        edge = net.getEdge(edge_id)
        # We want the node where this edge STARTS
        node_id = edge.getFromNode().getID() 
        print(f"  Edge '{edge_id}' starts at Node -> '{node_id}'")
    else:
        print(f"  Edge '{edge_id}' NOT FOUND in network. Pick a random node using SUMO-GUI.")

print("\nFor 'destinations':")
for edge_id in bad_destinations:
    if net.hasEdge(edge_id):
        edge = net.getEdge(edge_id)
        # We want the node where this edge ENDS
        node_id = edge.getToNode().getID()
        print(f"  Edge '{edge_id}' ends at Node   -> '{node_id}'")
    else:
        print(f"  Edge '{edge_id}' NOT FOUND in network.")

print("--------------------------------------") 