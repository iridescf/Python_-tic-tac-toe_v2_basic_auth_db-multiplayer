from functools import wraps

from flask import request, jsonify, g
from domain.service.exept import DatabaseError

class UserAuthenticator:
    def __init__(self, user_service):
        self.user_service = user_service


    def login_required(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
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
                    id = self.user_service.author_user(base)
                    if id:
                        g.user_id = id
                        return f(*args, **kwargs)
                    return jsonify({"status": "error","user": "need autoriztion"}), 401                
            except ValueError:
                    return jsonify({"status": "error", "message": "Invalid header format"}), 400
            except DatabaseError as e:
                return jsonify({"status": "fail","info": str(e)}), 500
        return decorated_function
