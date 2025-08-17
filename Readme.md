# 🖧 Multi-Client Chat System (TCP/UDP Ready)

This project is a **multi-client chat system** built in Python using **sockets** and **threads**.  
It allows multiple clients to connect to a central server and chat in real-time.

## 🚀 Features
- Supports multiple clients (using threading).
- Built on **TCP** sockets (UDP support can be added).
- Graceful shutdown of server with `Ctrl+C`.
- Client can exit by typing `bye`.
- Broadcasts messages to all connected clients.
- Simple and lightweight – no external libraries required.
- Includes architecture diagram.

## 🛠️ Tech Stack
- **Python 3**
- **Socket Programming**
- **Threading**

## 📂 Project Structure
```sh
multi-client-chat/
├── server.py # Chat server code
├── client.py # Chat client code
├── assets/ # Diagrams & images
│ └── architecture.png
├── README.md
└── LICENSE
```

## ⚡ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/multi-client-chat.git
cd multi-client-chat
```

### 2. Start the Server
```sh
python3 server.py

Chat server started...
```
### 3. Start a Client
```
python3 client.py
```

Now type messages and chat in real-time.
To leave the chat, type:
```sh
bye
```
## 📸 Architecture
<h1>
  <img src="./assets/artitecture.png" alt="Logo" width="550" style="vertical-align: middle;">
</h1>

## 🎬 Output
<h1>
  <img src="./assets/output.png" alt="Logo" width="850" style="vertical-align: middle;">
</h1>

## 🔮 Future Improvements

- Add UDP mode for lightweight communication.

- GUI client using Tkinter/React.

- Authentication system for users.

- Logging and message history.

## 📜 License

This project is licensed under the MIT [LICENSE](LICENSE) © 2025 Bhanu Katoch.

