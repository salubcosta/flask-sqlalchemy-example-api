from flask_openapi3 import OpenAPI, Info
from flask_cors import CORS

from database.database import Base, engine
from routes.projeto_routes import bp_projetos

info = Info(title="API de Projetos", version="1.0.0")

app = OpenAPI(__name__, info=info)

CORS(app=app)

# Criar BD
Base.metadata.create_all(engine)

# Registrar rotas
app.register_api(bp_projetos)

if __name__ == "__main__":
    app.run(debug=True)