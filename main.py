import asyncio
import websockets
 
async def play():
    print("Connecting to server...")
    async with websockets.connect("wss://game.ainm.no/ws?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiJjOTljODkzMC0wOGEwLTRjOTEtYjM1Yy1iMDI3Yzc0NjQwZWMiLCJ0ZWFtX2lkIjoiZjE5MTU2MTgtYzY4ZS00ODc5LTliYzItMTVmOGJlMjUyMzRkIiwibWFwX2lkIjoiYzg5ZGEyZWMtM2NhNy00MGM5LWEzYjEtODAzNmZjYTNkMGI3IiwibWFwX3NlZWQiOjcwMDEsImRpZmZpY3VsdHkiOiJlYXN5IiwiZXhwIjoxNzczMjQwNjIzfQ.KV76ggJthJLkbv67og36sNr6Y0T94ZnuyFMFmaR0Aeg") as ws:
        while True:
            print("Waiting for state...")
            state = await ws.recv()
            # ... decide actions ...
            print(state)
            await ws.send('{"actions": [...]}')
 
asyncio.run(play())


# wss://game.ainm.no/ws?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiJjOTljODkzMC0wOGEwLTRjOTEtYjM1Yy1iMDI3Yzc0NjQwZWMiLCJ0ZWFtX2lkIjoiZjE5MTU2MTgtYzY4ZS00ODc5LTliYzItMTVmOGJlMjUyMzRkIiwibWFwX2lkIjoiYzg5ZGEyZWMtM2NhNy00MGM5LWEzYjEtODAzNmZjYTNkMGI3IiwibWFwX3NlZWQiOjcwMDEsImRpZmZpY3VsdHkiOiJlYXN5IiwiZXhwIjoxNzczMjQwNjIzfQ.KV76ggJthJLkbv67og36sNr6Y0T94ZnuyFMFmaR0Aeg