items = [1, "hello", True] # A list can contain different types of items, they aren't exclusive to a specific type. This is a list of 3 items, an integer, a string and a boolean.
rgb = (255, 0, 0) # A tuple is similar to a list but it is immutable, meaning it cannot be changed after it is created. This is a tuple representing the RGB color red.
record  = ("Alice", 21, "Engineer") # This is a tuple representing a person's name, age and profession.
items.append(3.14) # This adds the float 3.14 to the end of the list 'items'.
# Lists are usually for a collection that may change. 
# Tuples are usually for a collection that should not change.
print(items) # This will print the list 'items' which now contains [1, "hello", True, 3.14].
users = ["Ada", "Grace", "Linus"] # This is a list of user names.
location = (53.35, -6.26) # This is a tuple representing a geographic location with latitude and longitude.
data =      {
            "name": "Alice",
            "age": 30,
            "city": "New York",
            "city_coordinates": (40.7128, -74.0060)
            } # This is a dictionary containing key-value pairs representing a person's name, age and city.


# In AWS style backend systems, engineers constantly create "keys" to store and retrieve data quickly. A dictionary is a data structure that allows you to store data in key-value pairs, making it easy to access and manipulate data based on unique keys. In this example, the dictionary 'data' contains keys like "name", "age", "city", and "city_coordinates" with their corresponding values. This allows for efficient data retrieval and organization in backend systems. 

request = {
    "user_id": 12345,
    "action": "login",
    "timestamp": "2024-06-01T12:00:00Z"
}
# This is a dictionary representing a user request in a backend system. It contains keys such as "user_id", "action", and "timestamp" with their corresponding values. This structure allows for easy access to specific information about the request, which is crucial for processing and handling user interactions in backend systems.

cache_1 = {}

request_key_1 = (request["user_id"], request["action"]) # This creates a tuple 'request_key' that combines the user_id and action from the request dictionary. This tuple can be used as a unique key to store and retrieve data in the cache dictionary.
cache_1[request_key_1] = request # This stores the entire request dictionary in the cache using the 'request_key' tuple as the key. This allows for quick retrieval of the request data based on the user_id and action, which is essential for efficient backend processing.

request_2 = {
        "booking_id": 67890,
        "user_id": 12345,
        "action": "book_flight",
        "timestamp": "2024-06-01T12:30:00Z",
        "flight_details": 
            {
                "flight_number": "ABC123",
                "departure_time" : "2024-06-15T08:00:00Z",
                "arrival_time": "2024-06-15T12:00:00Z",
                "payment_status": "paid"
            }     
}

flight_cache = {}
request_key_2 = (request_2["user_id"], request_2["flight_details"]["flight_number"])
# I don't want the user id to be displayed twice in the cache dictionary, so I will use the flight number as the second part of the key instead of the action. This way, I can store multiple flight bookings for the same user without overwriting previous entries in the cache. Each entry in the cache will be uniquely identified by the combination of user_id and flight_number, allowing for efficient retrieval of specific booking information based on these keys.
# Request_2 needs to be printed without the user_id and flight number, so I will remove those keys from the request_2 dictionary before storing it in the cache. This way, the cache will only contain the relevant flight details and timestamp, without redundant information about the user_id and flight number that is already part of the key. This approach keeps the cache organized and focused on the specific data needed for each booking entry. 
request_2_copy = request_2.copy()
request_2_copy.pop("user_id", None)
if "flight_details" in request_2_copy and isinstance(request_2_copy["flight_details"], dict):
    request_2_copy["flight_details"].pop("flight_number", None)
flight_cache[request_key_2] = request_2_copy
print(flight_cache)
# This creates a tuple 'request_key_2' that combines the user_id and action from the second request dictionary. This tuple can be used as a unique key to store and retrieve data in the cache dictionary.        


  

