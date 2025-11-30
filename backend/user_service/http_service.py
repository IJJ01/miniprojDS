from fastapi import FastAPI, HTTPException
import grpc
import users_pb2
import users_pb2_grpc

app = FastAPI()

channel = grpc.insecure_channel("localhost:50051")
stub = users_pb2_grpc.UserServiceStub(channel)

@app.post("/users")
def create_user(user: dict):
    try:
        grpc_request = users_pb2.CreateRequest(
            name=user.get("name"),
            email=user.get("email"),
            password=user.get("password")
        )

        grpc_response = stub.CreateUser(grpc_request)

        if grpc_response.success:
            return {
                "success": True,
                "user": {
                    "id": grpc_response.user.id,
                    "name": grpc_response.user.name,
                    "email": grpc_response.user.email,
                    "created_at": grpc_response.user.created_at
                },
                "message": grpc_response.message
            }
        else:
            raise HTTPException(status_code=400, detail=grpc_response.message)

    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=str(e))