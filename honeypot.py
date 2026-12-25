import socket, json, datetime

HOST = "0.0.0.0"
PORT = 2222
BANNER = b"SSH-2.0-OpenSSH_8.9p1 Ubuntu-3\r\n"
TIMEOUT = 5
MAX_BYTES = 1024
LOG_FILE = "log.jsonl"

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((HOST, PORT))
s.listen()
print(f"listening on {PORT}")

def log(entry):
	with open(LOG_FILE, "a") as f:
		f.write(json.dumps(entry) + "\n")

def handle(conn, addr):
	conn.settimeout(TIMEOUT)
	try:
		conn.sendall(BANNER)
		data = conn.recv(1024)
	except socket.timeout:
		data = b""
	entry = {
		"time": datetime.datetime.now().isoformat(),
		"ip": addr[0],
		"port": addr[1],
		"data": data.decode(errors="replace"),
		"raw_hex": data.hex()

	}
	log(entry)
	print(entry)

try:
	while True:
		conn, addr = s.accept()
		try:
			handle(conn, addr)
		except Exception as e:
			print("error handling", addr, "->", repr(e))
		finally:
			conn.close()
except KeyboardInterrupt:
	print ("\nshutting down")
finally:
	s.close()
