from pymongo import MongoClient
import gridfs
from bson import ObjectId

def get_file_by_id(file_id_str, output_path, uri, db_name, bucket_name="fs"):
    client = MongoClient(uri)
    db = client[db_name]
    fs = gridfs.GridFS(db, collection=bucket_name)

    file_id = ObjectId(file_id_str)
    grid_out = fs.get(file_id)

    with open(output_path, "wb") as f:
        f.write(grid_out.read())

    return output_path
