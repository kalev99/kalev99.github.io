# Imports
from pymongo import MongoClient
from bson.objectid import ObjectId 
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 
    # Initialize runtime variables
    #
    maxRecNum = 0;

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # Connection variables 
        # 
        USER = username 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        #
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)]

    def getNextRecNum(self):
        # Returns the next available record number.
        #
        # Set max rec num if it has not been set
        if self.maxRecNum <= 0:
            self.maxRecNum = max(self.collection.distinct("rec_num"), default=0, key=int)
        return self.maxRecNum + 1
            
    def create(self, data):
        # Creates a new record in the database.
        #
        if data is not None: 
            # If data is not null, create a new doc and add data
            nextRecNum = self.getNextRecNum()
            doc = {'rec_num': nextRecNum}
            doc.update(data)
            #
            # Attempt to write with non-null data and increment
            # maxRecNum if successful
            try:
                self.collection.insert_one(doc)
                self.maxRecNum = nextRecNum
                return True
            # Return false if doc could not be inserted
            except PyMongoError as e:
                return False
        else: 
            raise Exception("Nothing to save because data parameter is empty")

    def read(self, filters):
        # Searches the database for records matching the filter
        # and returns a list.
        #
        # Attempt to search if given non-null data
        if filters is not None:
            try:
                return list(self.collection.find(filters))
            # Return empty array if no docs found
            except PyMongoError as e:
                return []
        else:
            raise Exception("Nothing to find because filters parameter is empty")
        
    def update(self, filters, updates):
        # Searches the database for records matching the filter
        # and updates the key-value pairs for all matching records.
        #
        # Skips update if given null data
        if filters is None:
            raise Exception("Nothing to find because filters parameter is empty")
        if updates is None:
            raise Exception("Nothing to update because updates parameter is empty")
        #
        # Attempts to update matching docs
        try:
            result = self.collection.update_many(filters, {'$set': updates})
            return result.modified_count
        # Return 0 if no docs found to update
        except PyMongoError as e:
            return 0
                
    def delete(self, filters):
        # Removes matching records from the database
        #
        # Attempts to delete if given non-null data
        if filters is not None:
            try:
                result = self.collection.delete_many(filters)
                return result.deleted_count
            # Return 0 if no docs found to delete
            except PyMongoError as e:
                return 0
        else:
            raise Exception("Nothing to find because filters parameter is empty")
             