# Name: Ibrahim Khan
# Date: 11/11/2026

import socket # Imports Python's socket library for network communication

HOST = "127.0.0.1" # Localhost IP address
PORT = 5000 # Port number the server uses

balance = 100 # Initial bank account balance of $100

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # Creates an IPv4 TCP socket
server.bind((HOST, PORT)) # Assigns the server its IP address and port
server.listen() # Starts listening for incoming client connections

print(f"ATM Server listening on {HOST}:{PORT}") # Displays the server's IP address and port

while True: # Keeps the server running continuously
    connection, address = server.accept() # Waits for a client to connect
    print(f"Connected to client: {address}") # Displays the client's address

    while True: # Keeps the client connected for multiple requests
        data = connection.recv(1024) # Receives data from the client

        if not data: # Checks if the client disconnected
            break # Stops processing requests from this client

        request = data.decode() # Converts received bytes into a string

        if request == "BALANCE": # Checks if the client requested its balance
            response = f"Current balance: ${balance}" # Gets the balance stored on the server

        elif request.startswith("DEPOSIT "): # Checks if the client requested a deposit
            amount = request[8:] # Extracts the amount after the DEPOSIT command

            if not amount.isdigit() or int(amount) <= 0: # Rejects invalid deposit amounts
                response = "Invalid amount. Enter a positive whole number." # Creates an error message
            else: # Handles a valid deposit
                balance += int(amount) # Adds the deposit amount to the account balance
                response = f"Deposit successful! Current balance: ${balance}" # Confirms the deposit

        elif request.startswith("WITHDRAW "): # Checks if the client requested a withdrawal
            amount = request[9:] # Extracts the amount after the WITHDRAW command

            if not amount.isdigit() or int(amount) <= 0: # Rejects invalid withdrawal amounts
                response = "Invalid amount. Enter a positive whole number." # Creates an error message

            elif int(amount) > balance: # Checks if the withdrawal exceeds the balance
                response = "Insufficient funds. Withdrawal denied." # Prevents overdrawing the account

            else: # Handles a valid withdrawal
                balance -= int(amount) # Subtracts the withdrawal amount from the balance
                response = f"Withdrawal successful! Current balance: ${balance}" # Confirms the withdrawal

        else: # Handles unrecognized client requests
            response = "Invalid request" # Creates an error message

        connection.sendall(response.encode()) # Sends the response back to the client

    connection.close() # Closes the disconnected client's socket
