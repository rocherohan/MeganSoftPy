#Tuple Methods

# Fixed movie details and booked seat numbers
movie_details = ("Inception", "English", "7:30 PM")
seat_numbers = (12, 15, 12, 18, 20, 12)

print("Movie Name:", movie_details[0])
print("Language:", movie_details[1])
print("Show Time:", movie_details[2])

# Tuple methods
print("Seat 12 booking count:", seat_numbers.count(12))  # 3
print("First Seat 18 index:", seat_numbers.index(18))  # 3

# Unpacking a tuple
movie, language, show_time = movie_details
print(f"Unpacked -> Movie: {movie}, Language: {language}, Time: {show_time}")