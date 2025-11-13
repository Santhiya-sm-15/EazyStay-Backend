from bson import ObjectId

def helper(data):
    data["id"] = str(data["_id"])
    del data["_id"]
    return data