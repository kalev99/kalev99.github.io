########################################################
# animal_shelter.py
# Author: Caleb Baldwin
#
# Initializes database and adds CRUD functionality
########################################################

#  Imports
from pymongo import MongoClient
from pymongo.errors import PyMongoError

# Animal Shelter class
# Handles database initialization and defines CRUD functions 
class AnimalShelter(object):
    
    maxRecNum = 0; ### FIXME: Could result in race condition, update in enhancement three

    def __init__(self, username, password, host='local_host', port=27017, db='aac', col='animals'): 
        # Initializes mongo client connection, uses defaults if not provided
        uri = f"mongodb://{username}:{password}@{host}:{port}/"
        self.client = MongoClient(uri)
        self.database = self.client[db]
        self.collection = self.database[col]

    ### FIXME: Below is the old code copied over from CRUD_Python_Module.py
    ###        CRUD functionality will be updated as part of
    ###        enhancements two and three.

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