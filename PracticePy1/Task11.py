# Set functins / Students playing Cricket and Football
cricket_players = {"Arun", "Karthik", "Vijay", "Rahul"}
football_players = {"Vijay", "Rahul", "Sanjay", "Praveen"}

# Modifying a set
cricket_players.add("Ajay")  # Add a new player
cricket_players.discard("Ramesh")  # Safe remove (no error if missing)
cricket_players.remove("Karthik")  # Remove an existing player

# Set operations (comparing two sports teams)
print("All unique players (Union):", cricket_players.union(football_players))
print("Playing both sports (Intersection):", cricket_players.intersection(football_players))
print("Only Cricket (Difference):", cricket_players.difference(football_players))
print("Playing either sport, not both (Symmetric Diff):", cricket_players.symmetric_difference(football_players))

# Checking relationships
print("Is subset?:", {"Vijay"}.issubset(cricket_players))