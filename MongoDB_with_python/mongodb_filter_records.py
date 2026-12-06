import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]

new_query = {"code":"Code01"}

new_doc = new_col.find(new_query)

for x in new_doc:
    print(x)

for x1 in new_col.find().sort("name",-1):
    print(x1)