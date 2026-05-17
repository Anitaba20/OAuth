from flask import Flask
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)

oauth = OAuth(app)

google = oauth.register(
    name='google',
    client_id='GOOGLE_CLIENT_ID',
    client_secret='GOOGLE_SECRET',
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration'
)

if __name__ == '__main__':
    app.run()

