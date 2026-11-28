from flask import Flask
from superheroes import superheroes_bp

app = Flask(__name__)

app.register_blueprint(superheroes_bp)

if __name__ == "__main__":
    app.run(debug=True)