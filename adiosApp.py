from webApp import webAPP


class holaApp(webAPP):

    def analyze(self, req):
        parts = req.decode('utf8').split(' ', 2)
        return parts[1]

    def process(self, obj):
        if obj == '/':
            resp = "HTTP/1.1 200 OK\r\n\r\n<html><body><h1>Adios mundo cruel </h1></body></html>"
            return resp.encode('utf-8')
        elif obj == '/favicon.ico':
            resp = "HTTP/1.1 200 OK\r\n\r\n"
            return resp.encode('utf-8')
        else:
            resp = "HTTP/1.1 404 Not Found\r\n\r\n<html><body><h1>Recurso no encontrado </h1></body></html>"
            return resp.encode('utf-8')
if __name__ == "__main__":
    app = holaApp("localhost", 1234)