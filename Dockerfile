FROM python:3.11-slim
RUN pip install websockets
COPY chat_server.py /app/chat_server.py
CMD ["python", "/app/chat_server.py"]
