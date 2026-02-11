from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

print("MongoDB is Connected")

# Create database
database = client["mydatabase"]

# Create collection
collection = database["first_collection"]

print("Database and Collection Created Successfully")