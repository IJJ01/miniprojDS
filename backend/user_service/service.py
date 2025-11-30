import grpc
from concurrent import futures
import bcrypt
import users_pb2
import users_pb2_grpc
import psycopg2
import datetime

class UserService(users_pb2_grpc.UserServiceServicer):
    def __init__(self):
        try:
            self.db = psycopg2.connect(host="localhost",
                                       port=5432,
                                       database="users_db",
                                       user="postgres",
                                       password="ijj@123"
                                       )
            print("Connected to DB ✅")
        
        except Exception as e:
            print("Failed connection to DB ❌")
            print(f"Error: {e}")
            raise e
        
    def CreateUser(self, request, context):
    
        name = request.name
        email = request.email
        password = request.password
    
        print("📨 Received CreateUser request")
        print(f"Name: {name}")
        print(f"Email: {email}")
    
    
        if not name or name.strip() == "":
            return users_pb2.CreateReply(
                success=False,
                user=None,
                message="Name is required"
            )
    
        if not email or email.strip() == "":
            return users_pb2.CreateReply(
                success=False,
                user=None,
                message="Email is required"
            )
    
        if not password or password.strip() == "":
            return users_pb2.CreateReply(
                success=False,
                user=None,
                message="Password is required"
            )
    
        if "@" not in email:
            return users_pb2.CreateReply(
                success=False,
                user=None,
                message="Invalid email format"
            )
    
    
        cursor = self.db.cursor()
    
        try:
            cursor.execute(
                "SELECT * FROM users WHERE email = %s",
                (email,)  
            )
            existing_user = cursor.fetchone()
        
            if existing_user is not None:
                cursor.close()
                return users_pb2.CreateReply(
                    success=False,
                    user=None,
                    message="Email already exists"
                )
        

            password_bytes = password.encode('utf-8')  
            salt = bcrypt.gensalt()  
            hashed_bytes = bcrypt.hashpw(password_bytes, salt)  
            hashed_password = hashed_bytes.decode('utf-8')  
        
        
            cursor.execute("""
                INSERT INTO users (name, email, password)
                VALUES (%s, %s, %s)
                RETURNING id, name, email, created_at, updated_at
            """, (name, email, hashed_password))
        
        
            created_user = cursor.fetchone()
        
        
            self.db.commit()
        
        
            user_id = created_user[0]
            user_name = created_user[1]
            user_email = created_user[2]
            created_at = str(created_user[3])  
        
        
            user_message = users_pb2.User(
                id=user_id,
                name=user_name,
                email=user_email,
                created_at=created_at
            )
        
            response = users_pb2.CreateReply(
                success=True,
                user=user_message,
    message="User created successfully"
            )
        
        
            print(f"✅ User created successfully")
            print(f"User ID: {user_id}")
            print(f"Name: {user_name}")
            print(f"Email: {user_email}")
        
            cursor.close()
        
        
            return response
        
        except Exception as e:
            
            self.db.rollback()  
            print(f"❌ Error creating user: {e}")
        
            error_response = users_pb2.CreateReply(
                success=False,
                user=None,
                message=f"Error: {str(e)}"
            )
        
            cursor.close()
            return error_response