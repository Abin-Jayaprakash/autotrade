import requests
import json
from decouple import config

class CognitoService:
    def __init__(self):
        self.region = config('AWS_COGNITO_REGION', 'us-east-1')
        self.user_pool_id = config('AWS_COGNITO_USER_POOL_ID')
        self.client_id = config('AWS_COGNITO_CLIENT_ID')
        self.cognito_domain = config('AWS_COGNITO_DOMAIN')  # You'll need to create this

    def sign_up(self, username, password, email):
        """Register a new user using Cognito API"""
        url = f"https://{self.cognito_domain}.auth.{self.region}.amazoncognito.com/signup"
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
        }
        
        data = {
            'client_id': self.client_id,
            'username': username,
            'password': password,
            'user_attributes': f'email={email}',
        }
        
        try:
            response = requests.post(url, headers=headers, data=data)
            if response.status_code == 200:
                return {'success': True, 'message': 'User registered. Check email for confirmation code.'}
            else:
                return {'success': False, 'error': response.text}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def authenticate(self, username, password):
        """Authenticate user using Cognito API"""
        url = f"https://{self.cognito_domain}.auth.{self.region}.amazoncognito.com/oauth2/token"
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
        }
        
        data = {
            'grant_type': 'password',
            'client_id': self.client_id,
            'username': username,
            'password': password,
        }
        
        try:
            response = requests.post(url, headers=headers, data=data)
            if response.status_code == 200:
                tokens = response.json()
                return {
                    'success': True,
                    'access_token': tokens.get('access_token'),
                    'id_token': tokens.get('id_token'),
                    'refresh_token': tokens.get('refresh_token'),
                    'token_type': tokens.get('token_type'),
                }
            else:
                return {'success': False, 'error': response.json()}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def refresh_token(self, refresh_token):
        """Refresh access token"""
        url = f"https://{self.cognito_domain}.auth.{self.region}.amazoncognito.com/oauth2/token"
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
        }
        
        data = {
            'grant_type': 'refresh_token',
            'client_id': self.client_id,
            'refresh_token': refresh_token,
        }
        
        try:
            response = requests.post(url, headers=headers, data=data)
            if response.status_code == 200:
                tokens = response.json()
                return {
                    'success': True,
                    'access_token': tokens.get('access_token'),
                    'token_type': tokens.get('token_type'),
                }
            else:
                return {'success': False, 'error': response.json()}
        except Exception as e:
            return {'success': False, 'error': str(e)}
