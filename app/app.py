from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
        return jsonify({
                    "message": "Hello from your CI/CD Pipeline!",
                    "status": "running",
                    "source": "Flask App deployed via Jenkins + Docker + Kubernetes"
           })

        @app.route("/health")
        def health():
                return jsonify({"status": "healthy"}), 200


        # Important: This allows the app to run inside Docker + EC2 + Kubernetes
        if __name__ == "__main__":
            # 0.0.0.0 = Listen on all network interfaces (public + private)
            app.run(host="0.0.0.0", port=5000)

