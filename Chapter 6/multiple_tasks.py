import asyncio
import time

# First Task
async def api_call(url:str,delay:int=3):
    print("Fetching data from: ", url)
    await asyncio.sleep(delay)
    print("Data fetched from: ", url)
    
# Second Task
async def execution():
    time.sleep(5)
    print("Execution completeted!")

# Third Task
async def transformation():
    time.sleep(4)
    print("Transformation completed!")


async def main():

    # Creating Tasks with Gather
    tasks = await asyncio.gather(
        api_call("https://api1.com"),
        execution(),
        transformation(),
    )

    # Another way to create tasks with list comprehension
    # tasks = [api_call(url) for url in ["https://api1.com", "https://api2.com", "https://api3.com"]]
    # results = await asyncio.gather(*tasks)

    print("All API calls completed")

asyncio.run(main())