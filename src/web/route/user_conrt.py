from flask import request,jsonify,Blueprint
from domain.model.user import SignUpRequest
from domain.service.exept import DataError,DatabaseError

auth = Blueprint("auth", __name__)
container = None

def init_game_routes(container):
    user_service = container.user_repos_service
    @auth.post('/reg')
    def regestration():
        try: 
            data = request.get_json()
            uslogin = data['login']
            uspassw = data['password']
            if not uslogin.strip() or not uspassw.strip():
                return jsonify({"status": "error", "message":  "Emty login or password"}), 400
            if not uslogin.isascii() or not uspassw.isascii():
                return jsonify({"status": "error", "message":  "Use only ASCII for login and pass"}), 400
            if len(uspassw) < 3:
                return jsonify({"status": "error", "message":  "Password > 3 symb"}), 400
            sing=SignUpRequest(login=uslogin,password=uspassw)
            if user_service.reg_user(sing):
                return jsonify({"status": "success"}), 200
            return jsonify({"status": "error", "message":  "Login already used"}), 400
        except KeyError as e:
            return jsonify({"status": "error", "message":  f"Json invalid need: {str(e)}."}), 400
        except TypeError as e:
            return jsonify({"status": "error", "message": str(e)}), 400
        except AttributeError as e:
            return jsonify({"status": "error", "message": str(e)}), 400
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500


    @auth.get('/autor')
    def authorization():
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header:
                return jsonify({"status": "error", "message": "Missing Authorization Header"}), 400
            strheader = auth_header.split(" ")
            if len(strheader) != 2:
                return jsonify({"status": "error", "message": "Invalid Authorization Header format"}), 400
            aut_type, base = strheader

            if aut_type == 'Basic':
                if not base.strip():
                    return jsonify({"status": "error", "message":  "Emty basecode"}), 400
                id = user_service.author_user(base)
                if id:
                    return jsonify({"status": "succes","id": id}), 200
                return jsonify({"status": "Not found"}), 404
            return jsonify({"status": "Only Basic auth supported"}), 400
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
            

    