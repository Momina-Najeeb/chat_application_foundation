import socket
import threading

client_name = input("Enter your name: ")
client = socket.socket()

try:
    client.connect(('localhost',5555))

except:
    print("Error connection the server! ")
    exit()

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            
            if message == "Your name: " :
                client.send(client_name.encode())
            else:
                print(message)

        except:
            print("An unexpected error occured! ")
            client.close()

def send():
    while True:
        try:
            message = input()
            client.send(f"{client_name}: {message}".encode())
            
        except:
            print("Error sending message! ")
            client.close()



receive_thread = threading.Thread(target = receive)
send_thread = threading.Thread(target = send)

receive_thread.start()
send_thread.start()
