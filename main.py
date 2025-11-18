import json 
from src.infra.infra_mongo import get_conn_mongo
from src.infra.infra_oracle import get_conn_sql
from src.repository.database import *
from decouple import config

# env vars
USER = config("ORACLE_USER")
PWD = config("ORACLE_PASS")
DSN = config("ORACLE_DSN")
CLIENT = config("MONGO_URL")

file_path = "json_dataset.json"




def generate_json(json_data):
    with open(file_path, "w") as file:
        json.dump(json_data, file, indent=4, ensure_ascii=False)

    return file_path




def main():
    try:
        # conexões 
        conn = get_conn_sql(USER, PWD, DSN)
        mongo_client = get_conn_mongo(CLIENT)

        # executando e salvando os dados da procedure
        result = execute_json_procedure(conn)
        generate_json(result)

        # exportando os dados para o MongoDB
        with open(file_path, "r") as file:
            json_data = json.load(file)
            print('foi')
            mongo_result = insert_json_data(mongo_client, json_data)
            print(mongo_result)


    except Exception as e:
        print(f'Erro: {str(e)}')

    finally:
        conn.close()





if __name__ == "__main__":
    main()




