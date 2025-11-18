from pymongo import MongoClient


def get_conn_mongo(url):
    client = MongoClient(url)
    return client