import os
from flask import Flask

app = Flask(__name__)

# Add variables
db_name = os.environ.get('DB_NAME', 'default_db')
env_name = os.environ.get('ENV_NAME', 'development')

@app.route('/')
def hello():
    return f'Hello, Kubernetes!<br>DB Name: {db_name}<br>Env Name: {env_name}'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
