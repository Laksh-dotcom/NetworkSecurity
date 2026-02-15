import os
import json
import sys
from dotenv import load_dotenv
import certifi
import pandas as pd
import numpy as np
import pymongo
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from networksecurity.logging.logger import logging
from networksecurity.Exception.exception import NetworkSecurityExeption

load_dotenv()
Mongodb_url = os.getenv("mongo_url")

ca = certifi.where()

class NetworkDataExtract:
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityExeption(e, sys)
        
    def cv_to_json(self,  file_path):
        try:
            data = pd.read_excel(file_path)
            data.reset_index(drop=True, inplace=True)
            records = list(json.loads(data.T.to_json()).values())
            return records
        except Exception as e:
            raise NetworkSecurityExeption(e, sys)
        
    def insert_to_mongo(self, database, collection, records):
        try:
            # self.collection = collection
            # self.database = database
            # self.records = records

            self.mongo = pymongo.MongoClient(Mongodb_url, tls=True,
            tlsCAFile=certifi.where())
            db = self.mongo[database]
            collection_obj = db[collection]
            # self.records = self.database[self.collection]

            collection_obj.insert_many(records)

            return (len(records))
        
        except Exception as e:
            raise NetworkSecurityExeption(e, sys)
            
if __name__ == '__main__':
    FILE_PATH = "D:/ML 2/Network Security/Network_Data/phisingData.xlsx"
    DATABASE = "sharlaksh584_db_user"
    Collection = "NetworkData"
    networkobj = NetworkDataExtract()
    records = networkobj.cv_to_json(FILE_PATH)
    print(records)
    no_of_records = networkobj.insert_to_mongo(DATABASE, Collection, records)
    print(no_of_records)