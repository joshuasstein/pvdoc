from get_doc import get_file_by_id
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

output_file = get_file_by_id(
    file_id_str="69e9098102782f0fc3c9c81a",
    output_path="downloaded_spec_sheet.pdf",
    uri=uri,
    db_name=db_name,
    bucket_name="fs"
)

print(f"File saved to: {output_file}")
