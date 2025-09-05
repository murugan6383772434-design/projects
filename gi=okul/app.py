from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    output_block = ""

    if request.method == "POST":
        if "file" not in request.files:
            return render_template("index.html", result="⚠ No file uploaded")

        file = request.files["file"]

        if file.filename == "":
            return render_template("index.html", result="⚠ No file selected")

        # Fixed output (demo)
        output_block = """
===============================
 Extracted Text (Raw):
3 Phase Inlet
Vapor Outlet
Demister pad
Weir
Oil Outlet
Water Outlet

--- Final Counts ---
PC: 2
PT: 1
PV: 0
LC: 3
LT: 0
LV: 1
Total: 7
===============================
"""

    return render_template("index.html", result=output_block)

if __name__ == "__main__":
    app.run(debug=True)
