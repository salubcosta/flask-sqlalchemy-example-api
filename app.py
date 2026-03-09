from flask_openapi3 import OpenAPI, Info, Tag
from flask_cors import CORS
from flask import redirect

from database.database import Base, engine
from routes.projeto_routes import bp_projetos

info = Info(title="API de Projetos", version="1.0.0")

app = OpenAPI(__name__, info=info)

CORS(app=app)

# Criar BD
Base.metadata.create_all(engine)

# Registrar rotas
app.register_api(bp_projetos)

redirect_tag = Tag(name="Redirecionamento", description="Redirecionamento para docs do OpenAPI")
# Redirecionar para docs
@app.get("/", tags=[redirect_tag])
def home():
    """
    Rota para redirecionamento
    """
    return redirect("/openapi")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)