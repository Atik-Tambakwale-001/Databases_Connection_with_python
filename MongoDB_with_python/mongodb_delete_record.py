import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]
new_query = {"code":"Code11"}

new_col.delete_one(new_query)

for x in new_col.find():
    print(x)

q_query = {"code":{"$regex":"^Code03"}}
x = new_col.delete_many(q_query)

print(f"{x.deleted_count} Documents Deleted from the students collections")

remove_all = new_col.delete_many({})
print(f"{remove_all.deleted_count} Documents deleted from collection")