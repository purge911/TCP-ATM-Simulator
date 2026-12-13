# TCP ATM Simulator

A Python-based ATM simulator implementing TCP socket communication, client-server architecture, transaction processing, and server-side input validation.

## Overview

This project demonstrates network programming through a simulated Automated Teller Machine (ATM). The client communicates with the server over a TCP connection to perform banking operations. The server processes transaction requests, maintains the account balance, and returns appropriate responses to the client.

## Features

- TCP-based client-server communication
- Account balance inquiries
- Deposit and withdrawal operations
- Server-side account balance management
- Transaction validation and error handling
- Prevention of overdrafts and invalid transactions
- Command-line interface

## Technologies Used

- Python 3
- Python Socket Library
- TCP/IP
- Linux

## Project Structure

```text
TCP-ATM-Simulator/
├── client.py       # Client-side interface and communication
├── server.py       # Server-side transaction processing
├── .gitignore
└── README.md
```

## Installation and Usage

### Prerequisites

- Python 3
- Terminal or command prompt

No external Python libraries are required.

### 1. Clone the Repository

```bash
git clone https://github.com/purge911/TCP-ATM-Simulator.git
cd TCP-ATM-Simulator
```

### 2. Start the Server

```bash
python3 server.py
```

### 3. Start the Client

Open a separate terminal and run:

```bash
python3 client.py
```

Supply the appropriate server address and port if required.

## Supported Operations

| Operation | Description |
|---|---|
| BALANCE | Retrieve the current account balance |
| DEPOSIT | Deposit funds into the account |
| WITHDRAW | Withdraw funds from the account |

## Networking Concepts

This project demonstrates several fundamental computer networking concepts:

- Socket creation and TCP connection establishment
- Client-server architecture
- Application-layer protocol design
- Request-response communication
- Server-side state management
- Input validation and error handling

## Academic Background

Originally developed as a hands-on socket programming project for CSCE 47503 – Computer Networks at the University of Arkansas.

## Author

Ibrahim Khan
