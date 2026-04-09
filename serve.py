import os, http.server, socketserver
os.chdir("/Users/cass/Desktop/portfolio")
handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", 8090), handler) as httpd:
    httpd.serve_forever()
