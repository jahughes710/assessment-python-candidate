import asyncio

# Define an asynchronous function (coroutine) called say_hello

async def say_hello():
    print("Hello...")
    await asyncio.sleep(2)  # Non-blocking wait
    print("...World!")

# Invoke the say_hello function multiple times to demo concurrency
async def main():
    pass

# Entry point for asyncio programs
if __name__ == "__main__":
    asyncio.run(main())
