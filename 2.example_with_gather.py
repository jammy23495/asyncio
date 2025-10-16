import asyncio

async def boil_water():
    print("Boiling water...\n")
    await asyncio.sleep(10)
    print("Water boiled!\n")

async def chop_veggies():
    print("Chopping veggies...\n")
    await asyncio.sleep(5)
    print("Veggies chopped!\n")

async def heat_sauce():
    print("Heating sauce...\n")
    await asyncio.sleep(3)
    print("Sauce heated!\n")

async def main():
    print("\n==============================\nStarting salad preparation...\n==============================\n")
    start = asyncio.get_event_loop().time()
    await asyncio.gather(
        boil_water(),
        chop_veggies(),
        heat_sauce()
    )
    
    # Alternatively, you can create tasks individually and await them. You can cancel, check status and get results and exceptions this way.
    
    # task1 = asyncio.create_task(boil_water())
    # task2 = asyncio.create_task(chop_veggies())
    # task3 = asyncio.create_task(heat_sauce())
    # await task1
    # await task2
    # await task3
    
    # # Example of cancelling a task if needed
    # task1.cancel()  
    # task2.cancel()
    # task3.cancel()
    
    # # Check task status, results, and exceptions
    # task1_status = task1.done()
    # task2_status = task2.done()
    # task3_status = task3.done()
    # print(f"Task1 done: {task1_status}, Task2 done: {task2_status}, Task3 done: {task3_status}")

    # # Check task results and exceptions
    # task1_result = task1.result() if task1.done() else None
    # task2_result = task2.result() if task2.done() else None
    # task3_result = task3.result() if task3.done() else None
    # print(f"Task1 result: {task1_result}, Task2 result: {task2_result}, Task3 result: {task3_result}")
    
    # task1_exception = task1.exception() if task1.done() else None
    # task2_exception = task2.exception() if task2.done() else None
    # task3_exception = task3.exception() if task3.done() else None
    # print(f"Task1 exception: {task1_exception}, Task2 exception: {task2_exception}, Task3 exception: {task3_exception}")
    
    end = asyncio.get_event_loop().time()
    print("Salad is ready!\n==============================\n")
    print(f"Total time taken: {end - start:.2f} seconds\n")

if __name__ == "__main__":
    asyncio.run(main())