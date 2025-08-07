import socket
import threading

server = socket.socket()
server.bind(('localhost', 5555))
server.listen(3)
print("Server is waiting for the requests")

clients = []
names = []

def broadcast(message):
    for client in clients:
        client.send(message.encode())

def handle_client(client):
    while True:
        try:
            message = client.recv(1024).decode()
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            name = names[index]
            names.remove(name)
            broadcast(f"{name} left the chat! ")
            break

def receive():
    while True:
        client, address = server.accept()
        print("Connection established with ", address)

        client.send("Your name: ".encode())
        name = client.recv(1024).decode()
        names.append(name)
        clients.append(client)

        print(f"Name:  {name}")
        client.send("You are now added to the chat room! ".encode())
        broadcast(f"{name} joined the chat!")

        receive_thread =threading.Thread(target = handle_client, args = (client,))
        receive_thread.start()

receive()
