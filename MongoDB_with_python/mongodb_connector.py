import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]

new_dict = {"name":"Dony","code":"Code11"}
adding = new_col.insert_one(new_dict)

print(adding)