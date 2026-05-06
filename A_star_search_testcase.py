
def simulate_path(path, visited_order, total_cost):
    print("\nTruck traveling...\n")
    
    for node in path:
        print(f"Car is now at: {node}")
        time.sleep(1)
    
    print("\nDestination reached!")
    print("\nVisited Order:", visited_order)
    print("Optimal Path:", path)
    print("Total Cost:", total_cost)


#function call
if path is None:
    print("No path found!")
else:
    simulate_path(path, visited_order, total_cost)