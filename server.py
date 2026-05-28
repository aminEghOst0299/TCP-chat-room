import threading
import socket

host = "127.0.0.1"
port = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = []
nicknames = []

def broadcast(message):
    for client in clients:
        client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f'{nickname} left the chat!'.encode('ascii'))
            nicknames.remove(nickname)
            break

def receive():
    while True:
        
        client.send('NICK'.encode('ascii'))
        nickname = client.recv(1024).decode('ascii')
        nicknames.append(nickname)
        clients.append(client)

        client, address = server.accept()
        print(f"connected with {str(address)}")

        print(f"nickname of the client is {nickname}")
        broadcast(f"{nickname} joined the chat room".encode('ascii'))
        client.send("connect to the server".encode('ascii'))

        thread = threading.Thread(target=handle, args=(client, ))
        thread.start()

print("server is listening: ")
receive()