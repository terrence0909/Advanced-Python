class api_fetch:
    def fetch(self):
        print("Fetching data from api...")

class database_fetch:
    def fetch(self):
        print("Fetching data from database...")

class s3_fetch:
    def fetch(self):
        print("Fetching data from S3...")

obj = s3_fetch()
obj.fetch()
obj1 = api_fetch()
obj1.fetch()
obj2 = database_fetch()
obj2.fetch()