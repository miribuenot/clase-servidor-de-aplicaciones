import socket

class webAPP:
    def __init__(self, hostname, port):
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((hostname, port))
        server_socket.listen(5)
        print("Servidor iniciado en http://localhost:{port}/".format(port=port))
        try:
            while True:
                client_socket, address = server_socket.accept()
                print("Conexión establecida con", address)
                req = client_socket.recv(2048)
                print(req)

                obj = self.analyze(req)
                resp = self.process(obj)

                client_socket.send(resp)
                client_socket.close()
        except KeyboardInterrupt:
            print("Cerrando el servidor...")
            server_socket.close()

    def analyze(self, req ):
        return None

    def process(self, obj):
        resp = "HTTP/1.1 200 OK\r\n\r\n<html><body><h1>Clase base </h1></body></html>"
        return resp.encode('utf-8')

if __name__ == "__main__":
    app = webAPP("localhost", 1234)