import socketio
import eventlet
import os # Port detect karne ke liye

sio = socketio.Server(cors_allowed_origins='*')
app = socketio.WSGIApp(sio)

@sio.event
def connect(sid, environ):
    print(f"Shadow connected: {sid}")

@sio.on('stream_frame')
def handle_frame(sid, data):
    # Phone se data lekar Controller ko forward karna
    sio.emit('view_frame', data, skip_sid=sid)

if __name__ == '__main__':
    # Render dynamic port provide karta hai, default 5000 rakhenge
    port = int(os.environ.get('PORT', 5000))
    print(f"Shadow Relay Server is jumping on port {port}...")
    eventlet.wsgi.server(eventlet.listen(('', port)), app)