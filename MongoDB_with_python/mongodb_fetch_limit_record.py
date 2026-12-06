import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]

result_filter = new_col.find().limit(3)

for x in result_filter:
    print(x)