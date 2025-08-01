from config.config import collection
from bson import ObjectId
# CRUD

# create
def create(data):
    collection.insert_one(data);
    return [{"status": 200, "message" : "Data berhasil dibuat!"}]

# read
def read():
    return [{**data, "_id": str(data["_id"])} for data in collection.find({})]

# update
def update(id, data):
    collection.update_one({"_id": ObjectId(id)}, {"$set": data})
    return [{"status": 200, "message" : "Data berhasil diperbarui!"}]

# delete
def delete(id):
    collection.delete_one({"_id": ObjectId(id)})