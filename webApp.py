import socket

class webAPP:
    def __init__(self):
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind(("0.0.0.0", 1234))
        server_socket.listen(5)
        print('Servidor iniciado en http://localhost:1234/')
        while True:
            client_socket, address = server_socket.accept()
            print("Conexión establecida con", address)
            req = client_socket.recv(2048)

            obj = self.analyze(req)
            resp = self.process(obj)

            client_socket.send(resp)
            client_socket.close()

    def analyze(self, req ):
        pass

    def process(self, obj):
        pass

if __name__ == "__main__":
    app = webAPP()