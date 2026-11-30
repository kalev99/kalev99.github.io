########################################################
# animal_shelter.py
# Author: Caleb Baldwin
#
# Initializes database and adds CRUD functionality
########################################################

#  Imports
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from bson.objectid import ObjectId
from src.models.animal_record import AnimalRecord

# Animal Shelter class
# Handles database initialization and defines CRUD functions 
class AnimalShelter(object):
    def __init__(self, username, password, host='local_host', port=27017, db='aac', col='animals'): 
        # Initializes mongo client connection, uses defaults if not provided
        uri = f"mongodb://{username}:{password}@{host}:{port}/"
        self.client = MongoClient(uri)
        self.database = self.client[db]
        self.collection = self.database[col]
        #
        # Create index for rec_num for faster queries
        self.collection.create_index([("rec_num", -1)])
            
    def create(self, record: AnimalRecord):
        # Creates a new record in the database.
        # Skip update if record is null or not an AnimalRecord
        if (not isinstance(record, AnimalRecord)) or (record is None):
            raise TypeError("Invalid record format")
        #
        # Converts record to dictionary
        doc = record.model_dump(by_alias=True, exclude_none=True)
        # Generate rec_num by finding greatest and adding 1
        greatest_rec = self.collection.find_one({'rec_num': {'$type': 'number'}}, 
                                                sort=[('rec_num', -1)], 
                                                projection={'rec_num': 1, '_id': 0})
        doc['rec_num'] = greatest_rec['rec_num'] + 1
        #
        # Insert dictionary into database
        try:
            result = self.collection.insert_one(doc)
            return str(result.inserted_id)
        except PyMongoError:
            return ""

    def read(self, filters): ### FIXME: Could remove or expand filters
        # Searches the database for records matching the filter
        # and returns a list.
        # Attempt to search if given non-null data
        if filters is not None:
            try:
                return list(self.collection.find(filters))
            # Return empty array if no docs found
            except PyMongoError as e:
                return []
        else:
            raise Exception("Nothing to find because filters parameter is empty")
        
    def update(self, record: AnimalRecord):
        # Searches the database for matching record and updates it
        # Skip update if record is null or not an AnimalRecord
        if (not isinstance(record, AnimalRecord)) or (record is None):
            raise TypeError("Invalid record format")
        #
        # Set filters to id
        filters = {'_id': ObjectId(record.id)}
        #
        # Set updates to new information
        updates = record.model_dump(by_alias=True, exclude={'id'}, exclude_none=True)
        #
        # Attempt update and return result
        try:
            result = self.collection.update_one(filters, {'$set': updates})
            return result.modified_count
        except PyMongoError:
            return 0
                
    def delete(self, rec_id):
        # Removes matching records from the database
        # Attempts to delete if given non-null data
        if rec_id is not None:
            try:
                result = self.collection.delete_one({'_id': ObjectId(rec_id)})
                return result.deleted_count
            # Return 0 if no docs found to delete
            except PyMongoError as e:
                return 0
        else:
            raise Exception("Nothing to find because filters parameter is empty")