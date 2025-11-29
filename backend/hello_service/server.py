import grpc
from concurrent import futures
import time
import hello_pb2
import hello_pb2_grpc


class GreeterService(hello_pb2_grpc.GreeterServicer):
    def SayHello(self, request, context):
        print(f"recieved request from: {request.name}")
        message = f"Hello, {request.name}! Welcome to gRPC"
        return hello_pb2.HelloReply(message=message)
    

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    hello_pb2_grpc.add_GreeterServicer_to_server(GreeterService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("✅ gRPC Server is running on port 50051...")
    print("Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)
        print("\n ❌ Server stopped")


if __name__ == '__main__':
    serve() 