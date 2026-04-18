from dotenv import load_dotenv
import os

load_dotenv()

def get_secret(key, required=True):
    value = os.getenv(key)
    if required and not value:
        raise ValueError(f"Required secret '{key}' not found in environment. Check your .env file.")
    return value

def validate_secrets(required_keys):
    # Your implementation here
    # Hint: collect ALL missing keys first, then raise once with all of them listed
    
    missing_keys = []

    for key in required_keys:
        if os.getenv(key) is None:
            missing_keys.append(key)
    
    if missing_keys:
        raise ValueError(f"Missing required secrets: {', '.join(missing_keys)}")