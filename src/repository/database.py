import json
from oracledb import CLOB, Connection
from src.infra.infra_mongo import get_conn_mongo
from src.infra.infra_oracle import get_conn_sql


def execute_json_procedure(conn:Connection):
    cursor = conn.cursor()

    output = cursor.var(CLOB)
    cursor.callproc("PKG_GS_APP.PRC_EXPORT_DATASET_JSON", [output])

    data = output.getvalue()
    json_string = data.read()
    json_data = json.loads(json_string)

    cursor.close()
    return json_data


def insert_json_data(client, json_data):
    db = client["gs-banco"]
    collection = db["dataset"]
    result = collection.insert_one(json_data)

    return result.acknowledged