def my_decorator(fx):

    def main_one(*args):
        print("Before we do anything bro...just wait...")
        response = fx(*args)
        print("After we called that function broski...just watch now!")
        return response
    
    return main_one
@my_decorator
def fetch_data(url:str,path:str):
    return f"Fetching the data now from {url} and saving it to {path}"

response = fetch_data("https://example.com/data","/tmp/data.csv")
print(response)