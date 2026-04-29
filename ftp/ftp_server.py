from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer
import os

FTP_USER = "ftpuser"
FTP_PASS = "Ftp12345"
FTP_DIR = "/home/ftpuser/ftp"

os.makedirs(FTP_DIR, exist_ok=True)

authorizer = DummyAuthorizer()
authorizer.add_user(
    FTP_USER,
    FTP_PASS,
    FTP_DIR,
    perm="elradfmwMT"
)

handler = FTPHandler
handler.authorizer = authorizer
handler.passive_ports = range(21100, 21111)
handler.masquerade_address = "127.0.0.1"

server = FTPServer(("0.0.0.0", 2121), handler)

print("Servidor FTP iniciado en puerto 2121")
print("Usuario: ftpuser")
print("Directorio:", FTP_DIR)

server.serve_forever()