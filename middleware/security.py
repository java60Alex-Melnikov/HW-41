from fastapi import Depends, HTTPException, Security, status
from fastapi.security import APIKeyHeader
from service.stats_service import increment_request_count

API_KEY_HEADER = APIKeyHeader(name="access_token", auto_error=False)

USERS = {
    "user1": "user",
    "user2": "user",
    "admin": "admin"
}

def get_current_user(api_key: str = Security(API_KEY_HEADER)):
    if api_key in USERS:
        return api_key, USERS[api_key]
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing API Key",
    )

def check_permissions(required_role: str):
    def role_checker(user_data: tuple = Depends(get_current_user)):
        username, role = user_data
        if role != required_role and role != "admin":
             raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Operation not permitted",
            )
        increment_request_count(username)
        return username
    return role_checker

def verify_user(username: str = Depends(check_permissions("user"))):
    return username

def verify_admin(username: str = Depends(check_permissions("admin"))):
    return username
