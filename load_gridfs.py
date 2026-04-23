# Code to add a PDF as a GridFS
from pymongo import MongoClient
import gridfs
from dotenv import load_dotenv
import os
from urllib.parse import quote_plus

load_dotenv()

server   = os.getenv("Mongo_SERVER_DV")
username = os.getenv("Mongo_USERNAME_DVquery")
password = os.getenv("Mongo_PASSWORD_DVquery")
db_name  = os.getenv("MONGO_DB_NAME")

uri = (f"mongodb://{username}:{quote_plus(password)}@{server}/"
       f"?authSource={db_name}&authMechanism=SCRAM-SHA-256"
       f"&tls=true&tlsCAFile=%2FUsers%2Fjsstein%2FMongoDB-CA.pem&replicaSet=mgdv1_rs0")

client = MongoClient(uri)
db = client[db_name]
fs = gridfs.GridFS(db)

with open("REC400Alpha_Pure_Black.pdf", "rb") as f:
    file_id = fs.put(f, filename="REC400Alpha_Pure_Black.pdf")

