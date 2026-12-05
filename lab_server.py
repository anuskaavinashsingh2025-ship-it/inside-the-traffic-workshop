
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs


class LoginHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Inside the Traffic - Login Lab</title>
        </head>
        <body>
            <h2>Inside the Traffic - Login Lab</h2>

            <form method="POST" action="/login">
                <label>Username:</label>
                <input type="text" name="username" required>
                <br><br>

                <label>Password:</label>
                <input type="password" name="password" required>
                <br><br>

                <button type="submit">Login</button>
            </form>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode()

        data = parse_qs(body)

        username = data.get("username", [""])[0]
        password = data.get("password", [""])[0]

        print("\n--- Workshop Login Received ---")
        print("Username:", username)
        print("Password:", password)

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()

        self.wfile.write(
            b"<h2>Login submitted! Check Wireshark.</h2>"
        )


server = HTTPServer(("127.0.0.1", 8000), LoginHandler)

print("Inside the Traffic login lab is running.")
print("Open http://127.0.0.1:8000 in your browser.")
print("Press Ctrl+C to stop the server.")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    server.server_close()
