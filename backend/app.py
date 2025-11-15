import traceback
from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess
import tempfile
import os

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        # Try reading JSON first
        data = None
        try:
            data = request.get_json()
        except:
            pass

        # If JSON contains codeSnippet
        if data and "codeSnippet" in data:
            code = data["codeSnippet"]
        else:
            # Try reading form-data: request.form
            code = request.form.get("codeSnippet") or request.form.get("code")

        # Try reading raw text body
        if not code:
            code = request.data.decode("utf-8")

        if not code:
            return jsonify({"error": "No code provided"}), 400

        # Save code to temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".c") as temp:
            temp.write(code.encode())
            temp_path = temp.name

        output_binary = temp_path.replace(".c", "")

        # Compile the C file
        compile_process = subprocess.run(
            ["gcc", temp_path, "-o", output_binary],
            capture_output=True,
            text=True
        )

        if compile_process.returncode != 0:
            return jsonify({
                "error": "Compilation failed",
                "details": compile_process.stderr
            }), 400

        # Run strace (Linux only — will fail on Windows)
        strace_output = output_binary + "_trace.txt"

        strace_process = subprocess.run(
            ["strace", "-o", strace_output, output_binary],
            capture_output=True,
            text=True
        )

        # Read trace file
        with open(strace_output, "r") as f:
            trace_output = f.read()

        return jsonify({
            "syscalls": trace_output
        })

    except Exception as e:
        print("ERROR OCCURRED:", e)
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@app.route("/")
def home():
    return "Backend running!"


if __name__ == "__main__":
    app.run(port=5000, debug=True)
