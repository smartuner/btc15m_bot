import websocket
import json

def on_message(ws, message):
    data = json.loads(message)
    print("Update erhalten:")
    print(json.dumps(data, indent=2))

def on_error(ws, error):
    print("Fehler:", error)

def on_close(ws, close_status_code, close_msg):
    print("WebSocket Verbindung geschlossen")

def on_open(ws):
    # Subscription-Nachricht für das Orderbuch des Events 1761554700
    subscribe_message = {
        "type": "subscribe",
        "channels": [
            f"orderbook_1761554700_up",    # Up-Markt-Kanal (bitte überprüfen)
            f"orderbook_1761554700_down"   # Down-Markt-Kanal (bitte überprüfen)
        ]
    }
    ws.send(json.dumps(subscribe_message))
    print("Subscription gesendet")

if __name__ == "__main__":
    websocket.enableTrace(True)
    ws_url = "wss://gamma-websocket.polymarket.com"  # Offizielle Polymarket WebSocket-URL

    ws = websocket.WebSocketApp(
        ws_url,
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close
    )

    ws.run_forever()
