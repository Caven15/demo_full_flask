import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from dal.database import init_db, test_connexion, seed_data
from flask import Flask, jsonify
from api.routes.task_routes import task_bp

load_dotenv()

app = Flask(__name__)
app.json.sort_keys = False


def startup():
	if test_connexion():
		init_db(delete=True)
		seed_data()
		print("[✅] Db initialisé avec succès")


startup()

@app.route("/")
def test():
	return jsonify({
		"test" : "toto"
	})

app.register_blueprint(task_bp)

if __name__ == "__main__":
	app.run(debug=True, port=5000)