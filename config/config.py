from pymongo import MongoClient

host = MongoClient("mongodb://localhost:27017/")
db = host["NAMA_DB_KALIAN"]
collection = db["NAMA_COLLECTION_KALAIN"]