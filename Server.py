import deleteU
import zmq
import json
import sign_in
import sign_up

def JDump(data):
    with open("data.json", 'w') as f:
        json.dump(data, f, indent=4)

def sign_in(message,data):
    print("signin")
    retMessage = sign_in.sign_in(message[1], message[2], data) #Sends the username and password
    socket.send_string(retMessage)
    JDump(data)

def sign_up(message,data):
    print("Signup")
    retMessage = sign_up.sign_up(message[1], message[2], data)#Sends the username and password
    socket.send_string(retMessage)
    JDump(data)

def delete_user(message,data):
    retMessage = deleteU.delete_user(message[1], data)
    socket.send_string(retMessage)
    JDump(data)

def create_server():
    #initilises the socket
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind("tcp://*:5558")
    return socket

def retrieve_data():
    #read JSON Database's data
    with open('data.json', 'r') as file:
            data = json.load(file)
            return data

def run_server():
    socket = create_server()
    data = retrieve_data()
    while True:
        #  Wait for next request from client
        message = socket.recv()

        #changes the received JSON to normal data
        message = json.loads(message)
        print(message)

        #process message
        if message[0] == 1:
              sign_in(message,data)
        elif message[0] == 2:
              sign_up(message,data)     
        elif message[0] == 3:
              delete_user(message,data)
          
if __name__ == "__main__":
    create_server()
