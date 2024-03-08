# podman-chat

Bare-bones WebSocket chat server in a container. One Python file, one Dockerfile.

```bash
docker build -t chat .
docker run -p 6789:6789 chat
```

Connect any WebSocket client to `ws://localhost:6789` and messages get broadcast to everyone else. That's it.

Written as a learning exercise for async Python + containerisation.
