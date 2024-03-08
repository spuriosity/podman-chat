import asyncio
import websockets

connected = set()

print("Starting")


async def chat_handler(websocket):
    # Reference the var outside the asyncio function
    global connected
    # Add the websocket on connection
    connected.add(websocket)
    try:
        # Once connected, look for messages on the websocket
        # async for will asynchronously iterate over the messages
        # - How can i trigger multiple simultaneous messages? Why is this necessary?
        #   -  By using async for, the server efficiently waits for new messages without wasting CPU resources polling for them.
        # - What does async within async mean?
        async for message in websocket:
            for conn in connected:
                if conn != websocket:
                    await conn.send(message)
    except Exception as e:
        print(e)
    finally:
        connected.remove(websocket)


# Start a websocket server listening on all ports
start_server = websockets.serve(chat_handler, "0.0.0.0", 6789)

print("Initialising websockets server")
asyncio.get_event_loop().run_until_complete(start_server)
print("Looping")
asyncio.get_event_loop().run_forever()

print("Ending")
