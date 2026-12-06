import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]

finding = new_col.find_one()
print(finding)

print("Fetch All Records:")
for record in new_col.find():
    print(record)