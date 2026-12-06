import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]

new_q = {"code":"Code00"}
new_vals = {"$set":{"code":"CodeZero"}}

new_col.update_one(new_q,new_vals)

for x in new_col.find():
    print(x)