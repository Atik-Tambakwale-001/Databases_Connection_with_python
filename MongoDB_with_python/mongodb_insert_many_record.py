import pymongo

new_client = pymongo.MongoClient('mongodb://localhost:27017/')
new_db = new_client['data_test']

new_col = new_db["students"]
list_of_students = [
    {"name":"student00","code":"Code00"},
    {"name":"student01","code":"Code01"},
    {"name":"student02","code":"Code02"},
    {"name":"student03","code":"Code03"},
    {"name":"student04","code":"Code04"},
    {"name":"student05","code":"Code05"},
]
adding = new_col.insert_many(list_of_students)

print(adding)