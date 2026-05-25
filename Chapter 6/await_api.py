# import time

# def api_call():
#     time.sleep(3)
#     return "Here you go bra!"

# def execute():
#     print("Executing API call...")
#     result = api_call()
#     print("Data fetched: ", result)

# execute()

import asyncio

async def api_call():
    await asyncio.sleep(3)
    return "Orders Data"

async def execute():
    print("Executing API call")
    result = await api_call()
    print("Data fetched: ", result)

asyncio.run(execute())
    