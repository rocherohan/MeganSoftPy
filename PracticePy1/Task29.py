def parse_age(raw_text):
    try:
        age = int(raw_text)            # Risky step!
    except ValueError:
        print(f"'{raw_text}' is not a valid number.")
        return None
    else:
        print("Conversion worked cleanly!")
        return age
    finally:
        print("--- Finished parse_age ---")

print(parse_age("25"))     # try -> else -> finally -> returns 25
print(parse_age("twenty")) # try (error!) -> except -> finally -> returns None
