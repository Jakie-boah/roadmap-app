from collections import defaultdict

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Response
from fastapi.responses import HTMLResponse
from structlog import get_logger
from uuid import uuid4

app = FastAPI()

html = """
<!DOCTYPE html>
<html>
    <head>
        <title>Chat</title>
    </head>
    <body>
        <h1>WebSocket Chat</h1>
        <h2>Your ID: <span id="ws-id"></span></h2>
        <form action="" onsubmit="sendMessage(event)">
            <input type="text" id="messageText" autocomplete="off"/>
            <button>Send</button>
        </form>
        <ul id='messages'>
        </ul>
        <script>
            var session_id = document.querySelector("#ws-id").textContent;
            var ws = new WebSocket(`ws://127.0.0.1:8002/ws`);

            ws.onmessage = function(event) {
                var messages = document.getElementById('messages')
                var message = document.createElement('li')
                var content = document.createTextNode(event.data)
                message.appendChild(content)
                messages.appendChild(message)
            };
            function sendMessage(event) {
                var input = document.getElementById("messageText")
                ws.send(input.value)
                input.value = ''
                event.preventDefault()
            }
        </script>
    </body>
</html>
"""


class ConnectionManager:
    def __init__(self):
        self.active_connections: dict[int | str, set[WebSocket]] = defaultdict(set)

    async def connect(self, client_id, websocket: WebSocket):
        await websocket.accept()
        self.active_connections[client_id].add(websocket)

    def disconnect(self, client_id, websocket: WebSocket):
        self.active_connections[client_id].discard(websocket)

        if not self.active_connections[client_id]:
            del self.active_connections[client_id]

    async def send_personal_message(self, client_id, message: str):
        for ws in self.active_connections[client_id]:
            await ws.send_text(message)


manager = ConnectionManager()
logger = get_logger()


@app.get("/")
async def get(response: Response, session_id: str | None = None):
    session_id = session_id or str(uuid4())

    logger.info(session_id)

    html_with_id = html.replace(
        "Your ID: <span id=\"ws-id\"></span>",
        f'Your ID: <span id="ws-id">{session_id}</span>'
    )

    resp = HTMLResponse(html_with_id)

    resp.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,  # JS не может читать — защита от XSS
        samesite="strict",
    )

    return resp


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    logger.info(f"websocket.cookies.get(session_id) - {websocket.cookies.get("session_id")}")
    session_id = websocket.cookies.get("session_id")

    if not session_id:
        logger.info("close")
        await websocket.close(code=1008)
        return

    logger.info(session_id)

    logger.info(f"алоооо - {session_id}")

    await manager.connect(session_id, websocket)

    try:
        while True:
            data = await websocket.receive_text()

            logger.info(manager.active_connections)

            await manager.send_personal_message(session_id, f"You wrote: {data}")

    except WebSocketDisconnect:
        logger.info(f"Client #{session_id} left the chat")
        manager.disconnect(session_id, websocket)
