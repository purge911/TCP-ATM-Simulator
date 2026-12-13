# Name: Ibrahim Khan
# Date: 11/11/2026

import socket # Imports Python's socket library for network communication

HOST = "127.0.0.1" # IP address of the server
PORT = 5000 # Port number the server is listening on

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # Creates an IPv4 TCP socket
client.connect((HOST, PORT)) # Connects the client to the server

print("Connected to ATM Server!") # Confirms the connection was successful

while True: # Keeps displaying the ATM menu until the user exits
    print("\n===== ATM MENU =====") # Displays the menu heading
    print("1. Check Balance") # Option to check the account balance
    print("2. Deposit Money") # Option to deposit money
    print("3. Withdraw Money") # Option to withdraw money
    print("4. Exit") # Option to exit the ATM

    choice = input("Enter your choice: ") # Gets the user's menu selection

    if choice == "1": # Checks if the user selected balance inquiry
        client.sendall("BALANCE".encode()) # Sends a balance request to the server
        response = client.recv(1024).decode() # Receives the server's response
        print(response) # Displays the balance returned by the server

    elif choice == "2": # Checks if the user selected deposit
        amount = input("Enter deposit amount: ") # Gets the amount the user wants to deposit
        client.sendall(f"DEPOSIT {amount}".encode()) # Sends the deposit request to the server
        response = client.recv(1024).decode() # Receives the server's response
        print(response) # Displays the deposit result

    elif choice == "3": # Checks if the user selected withdrawal
        amount = input("Enter withdrawal amount: ") # Gets the amount the user wants to withdraw
        client.sendall(f"WITHDRAW {amount}".encode()) # Sends the withdrawal request to the server
        response = client.recv(1024).decode() # Receives the server's response
        print(response) # Displays the withdrawal result

    elif choice == "4": # Checks if the user selected exit
        print("Exiting ATM...") # Displays an exit message
        break # Stops the menu loop

    else: # Handles invalid menu selections
        print("Invalid option. Please try again.") # Displays an error message

client.close() # Closes the connection to the server
