import grpc
from concurrent import futures
import users_pb2_grpc
from service import UserService
import time

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    users_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)

    server.add_insecure_port("[::]:50051")
    
    print("🚀 gRPC Server running on port 50051")
    server.start()
    server.wait_for_termination()

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)
        print("\n ❌ Server stopped")


if __name__ == '__main__':
    serve() 