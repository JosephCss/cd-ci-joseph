from flask import Flask, render_template_string

app = Flask(__name__)

LANDING_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Landing</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            color: #1a1a2e;
            line-height: 1.6;
        }
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 5%;
            background: #fff;
            box-shadow: 0 2px 8px rgba(0,0,0,.08);
            position: sticky;
            top: 0;
        }
        .logo { font-size: 1.4rem; font-weight: 700; color: #4f46e5; }
        nav a {
            margin-left: 1.5rem;
            text-decoration: none;
            color: #444;
        }
        nav a:hover { color: #4f46e5; }
        .hero {
            text-align: center;
            padding: 6rem 5%;
            background: linear-gradient(135deg, #4f46e5, #7c3aed);
            color: #fff;
        }
        .hero h1 { font-size: 3rem; margin-bottom: 1rem; }
        .hero p { font-size: 1.2rem; opacity: .9; margin-bottom: 2rem; }
        .btn {
            display: inline-block;
            padding: .8rem 2rem;
            background: #fff;
            color: #4f46e5;
            border-radius: 50px;
            text-decoration: none;
            font-weight: 600;
        }
        .btn:hover { transform: scale(1.05); }
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            padding: 5rem 5%;
            max-width: 1100px;
            margin: 0 auto;
        }
        .card {
            background: #f8f9ff;
            border-radius: 12px;
            padding: 2rem;
            text-align: center;
        }
        .card h3 { color: #4f46e5; margin-bottom: .5rem; }
        footer {
            text-align: center;
            padding: 2rem;
            background: #1a1a2e;
            color: #aaa;
        }
    </style>
</head>
<body>
    <header>
        <div class="logo">MiMarca</div>
        <nav>
            <a href="#features">Características</a>
            <a href="#contacto">Contacto</a>
        </nav>
    </header>

    <section class="hero">
        <h1>Tu producto aquí</h1>
        <p>Una descripción breve y convincente de lo que ofreces.</p>
        <a href="#contacto" class="btn">Comenzar ahora</a>
    </section>

    <section class="features" id="features">
        <div class="card">
            <h3>Rápido</h3>
            <p>Descripción corta de la primera característica.</p>
        </div>
        <div class="card">
            <h3>Simple</h3>
            <p>Descripción corta de la segunda característica.</p>
        </div>
        <div class="card">
            <h3>Seguro</h3>
            <p>Descripción corta de la tercera característica.</p>
        </div>
    </section>

    <footer id="contacto">
        <p>&copy; 2026 MiMarca — Todos los derechos reservados.</p>
    </footer>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(LANDING_HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
