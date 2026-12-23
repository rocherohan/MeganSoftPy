books = ["Python", "Java", "C++"]

books.append("JavaScript")  # Add to end
books.insert(1, "HTML")  # Insert at specific index
books.extend(["CSS", "SQL"])  # Add multiple items
books.remove("Java")  # Remove by value
last_book = books.pop()  # Remove and return last item
books.sort()  # Sort alphabetically

print("Sorted Books:", books)
print("Count of Python:", books.count("Python"))
print("Index of C++:", books.index("C++"))

books.reverse()  # Reverse order
books_copy = books.copy()  # Make a shallow copy
books.clear()  # Empty the list

print("Cleared Books:", books, "| Backup Copy:", books_copy)