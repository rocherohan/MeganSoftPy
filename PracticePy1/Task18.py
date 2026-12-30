cars = [
    {"brand": "Toyota", "available": True},
    {"brand": "Honda", "available": False},
    {"brand": "BMW", "available": True},
    {"brand": "Hyundai", "available": False},
    {"brand": "Audi", "available": True}
]

available_cars = [
    car["brand"] for car in cars if car["available"]
]

print("Available Cars:", available_cars)