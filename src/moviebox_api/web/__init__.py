from flask import Flask

def create_app():
    app = Flask(__name__)
    # Add any configuration or initialization here
    return app