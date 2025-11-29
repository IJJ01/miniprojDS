from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import grpc
import hello_pb2
import hello_pb2_grpc


class HelloHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8'))
        
        name = data.get('name', 'World')
        
        # 🔥 HERE'S THE MAGIC: Call the gRPC server!
        with grpc.insecure_channel('localhost:50051') as channel:
            stub = hello_pb2_grpc.GreeterStub(channel)
            grpc_request = hello_pb2.HelloRequest(name=name)
            grpc_response = stub.SayHello(grpc_request)
            response_message = grpc_response.message
        
        print(f"📨 Received request from: {name}")
        print(f"🎯 gRPC responded with: {response_message}")
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {'message': response_message}
        self.wfile.write(json.dumps(response).encode('utf-8'))


def run_http_server():
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, HelloHandler)
    print('✅ HTTP Server running on port 8000...')
    print('🔗 Will forward requests to gRPC server on port 50051')
    print('Press Ctrl+C to stop')
    httpd.serve_forever()


if __name__ == '__main__':
    run_http_server()
