from pymongo import MongoClient

MONGO_URI = 'mongodb://localhost:27017'
client = MongoClient(MONGO_URI)
db = client['Restaurant_Database']

menu_collection = db['Menu']
order_collection = db['Order']
customer_collection = db['Customer']
