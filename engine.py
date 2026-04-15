import osmnx as ox
import networkx as nx

def get_graph():
    # Downloads the street network for Indiranagar, Bengaluru
    G = ox.graph_from_place("Indiranagar, Bengaluru, India", network_type="drive")
    G = ox.add_edge_speeds(G)
    G = ox.add_edge_travel_times(G)
    return G

def calculate_smart_route(G, orig_lat, orig_lon, dest_lat, dest_lon, congestion_multiplier=1.0):
    # Snap coordinates to the nearest network nodes
    orig_node = ox.distance.nearest_nodes(G, orig_lon, orig_lat)
    dest_node = ox.distance.nearest_nodes(G, dest_lon, dest_lat)
    
    # Calculate custom edge weights dynamically
    for u, v, k, data in G.edges(keys=True, data=True):
        # We penalize travel time by the congestion factor
        data['smart_weight'] = data.get('travel_time', 10) * congestion_multiplier
        
    return nx.shortest_path(G, orig_node, dest_node, weight='smart_weight')