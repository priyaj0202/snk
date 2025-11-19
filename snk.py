from flask import Flask, request, render_template_string

app = Flask(__name__)

# Jinja2 autoescapes variables by default in HTML templates
TEMPLATE = """
<!doctype html>
<title>Greeting</title>
<h1>Hello, {{ name }}</h1>
"""

@app.route("/greet")
def greet():
    name = request.args.get("name", "there")
    # No manual concatenation; rely on template autoescape
    return render_template_string(TEMPLATE, name=name)

if __name__ == "__main__":
    app.run(debug=True)
