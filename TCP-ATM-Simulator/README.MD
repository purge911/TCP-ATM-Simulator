# Name: Ibrahim Khan
# Date: 11/11/2026


CSCE 47503 - Computer Networks
ATM TCP Socket Programming Assignment

Files:
server.py - Maintains the bank account and processes transactions.
client.py - Allows the user to interact with the ATM.
readme.txt - Instructions for running the programs.

Requirements:
Python 3

How to Run:

1. Open a terminal in the folder containing the three files.

2. Start the server:
   python3 server.py

3. Open a second terminal in the same folder.

4. Start the client:
   python3 client.py

5. Select an option from the ATM menu:
   1 - Check Balance
   2 - Deposit Money
   3 - Withdraw Money
   4 - Exit

6. Enter positive whole numbers for deposits and withdrawals.

7. Select option 4 to exit the client.

8. Press Ctrl+C in the server terminal to stop the server.

Program Information:
- The account starts with a balance of $100.
- The server performs all banking calculations.
- The client communicates with the server using TCP sockets.
- Invalid transaction amounts are rejected.
- Withdrawals cannot exceed the available balance.
- The balance remains available across multiple client
  connections while the server continues running.
- The client and server use localhost (127.0.0.1) and port 5000.