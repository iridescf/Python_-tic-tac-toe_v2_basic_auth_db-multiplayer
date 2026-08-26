from flask import Flask
from di.container import Container
from datasource.db import init_db, ScopedSessionFactory

def create_app():
    app = Flask(__name__)
    init_db() 
    container = Container()
    from web.route.controller import init_game_routes, bp
    init_game_routes(container)
    app.register_blueprint(bp)
    from web.route.user_conrt import init_game_routes, auth
    init_game_routes(container)
    app.register_blueprint(auth)
    @app.teardown_appcontext
    def shutdown_session(exception=None):
        ScopedSessionFactory.remove()
    return app

