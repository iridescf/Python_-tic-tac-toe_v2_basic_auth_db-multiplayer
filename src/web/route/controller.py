from flask import request,jsonify,Blueprint,g


from web.model.model import BoardWeb,GameWeb
from web.mapper.mapperweb import WebMapper
from web.authenticator.UserAuth import UserAuthenticator
from domain.model.current_game import GameState,GameType
from domain.service.exept import DataError,DatabaseError


bp = Blueprint("game_bp", __name__)
container = None


def init_game_routes(container):
    
    service = container.service
    repos_service = container.repos_service
    user_service = container.user_repos_service
    auth = UserAuthenticator(user_service=user_service)
    

    @bp.put('/games/<uuid:game_id>')
    @auth.login_required
    def game_put(game_id):
        try: 
            player = g.user_id
            game_db = repos_service.get_by_id(game_id)
            if game_db is None:
                return jsonify({"status": "error1", "message": f"No game game_id:{game_id}"}), 400
            checkgame = GameWeb(id=game_db.id,player=game_db.player_1.id,player_2=game_db.player_2.id,player_curr=game_db.player_curr,game_type=game_db.type,game_status=game_db.state,board=None)
            if checkgame.id != game_id:
                return jsonify({"status": "error2", "message": f"URL:id not eq game_id:{game_id}"}), 400
            if checkgame.player != player and checkgame.player_2 != player:
                return jsonify({"status": "error4", "message": f"Is not your game. game_id:{checkgame.id}"}), 400
            if checkgame.game_status != GameState.TURN:
                return jsonify({"status": "error3", "message": f"Game status: {checkgame.game_status}. game_id:{checkgame.id}"}), 400
            if checkgame.player_curr != player:
                return jsonify({"status": "error5", "message": f"Is not your turn. game_id:{game_db.id}"}), 400
            
            data = request.get_json()
            move = data['move']
            if not (isinstance(move, int)):
                raise ValueError("Move must be from 1 to 9")
            if not (0 < move < 10):
                raise ValueError("Move must be from 1 to 9")
            
            board_new=BoardWeb(game_db.board.copy_matrix())
            webgame = GameWeb(id=game_db.id,player=game_db.player_1.id,player_2=game_db.player_2.id,player_curr=game_db.player_curr,game_type=game_db.type,game_status=None,board=board_new) #board=BoardWeb (matrix=board_from_web)

            mappedweb = WebMapper.web_to_domain(webgame)

            symb = game_db.cur_symb()
            mappedweb.board.set_cell(row=(move-1) // 3,col=(move-1) % 3,value=ord(symb))
            

            service.validate_board(game_db.board,mappedweb.board)  
            mappedweb.state=service.game_end(mappedweb)
            if mappedweb.state == GameState.TURN:
                if mappedweb.type == GameType.PVP:
                    mappedweb.change_player()
                elif mappedweb.type == GameType.PVE:
                    mappedweb.board.set_cell(*service.next_move(mappedweb)[:2],ord(mappedweb.player_2.symb))
                    mappedweb.state=service.game_end(mappedweb)
            repos_service.save_current_game(mappedweb)
            answer = WebMapper.domain_to_web(mappedweb)
            return jsonify({"status": "success", "message": f" matrix: {answer.board} end:{answer.game_status}, your sign: {ord(game_db.cur_symb())}"}), 200 
        except ValueError as e:
            return jsonify({"status": "error",  "details": str(e), "message": f"Move is invalid. Board for you move: {game_db.board}, your sign: {ord(game_db.cur_symb())}"}), 400
        except TypeError as e:
            return jsonify({"status": "error", "message": f"{str(e)} Board for you move: {game_db.board}, your sign: {ord(game_db.cur_symb())}"}), 400
        except KeyError as e:
            return jsonify({"status": "error", "message":  f"Json invalid need: {str(e)}. Board for you move: {game_db.board}, your sign: {ord(game_db.cur_symb())}"}), 400
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500

    @bp.post('/games')
    @auth.login_required
    def game_post():
        try: 
            data = request.get_json()
            player = g.user_id
            game_type = str(data['type']).upper().strip()
            if not game_type:
                return jsonify({"status": "error", "message":  "game type"}), 400
            if game_type not in [GameType.PVP, GameType.PVE]:
                return jsonify({"status": "error", "message":  "Only PVP PVE game type"}), 400
            if game_type == GameType.PVP:
                game_status = GameState.WHAIT
            else:
                game_status = GameState.TURN
            new_game = GameWeb(id=None,player=player,player_2=None,player_curr=None,game_type=game_type,game_status=game_status,board=None)
            game_db =  repos_service.save_current_game(WebMapper.web_to_domain(new_game))
            result = WebMapper.domain_to_web(game_db)
            return jsonify({"status": "success", "message": f"New game id. Create new game. id: {result.id} "}), 200
        except TypeError as e:
            return jsonify({"status": "error", "message": str(e)}), 400
        except ValueError:
            return jsonify({"status": "error", "message": "Need type 'PVP' or 'PVE'"}), 400
        except KeyError as e:
            return jsonify({"status": "error", "message":  f"Json invalid need: {str(e)}"}), 400
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500


    @bp.get('/games/available')
    @auth.login_required
    def games_get():
        try: 
            player = g.user_id
            avail_games = repos_service.get_avail_games(player)
            mapp_con = list(map(WebMapper.domain_to_web,avail_games["avail_conn"]))
            mapp_move = list(map(WebMapper.domain_to_web,avail_games["avail_move"]))

            result_con = [ {"game_id":i.id, "creator_id":i.player} for i in mapp_con]
            result_move = [ {"game_id":i.id, "creator_id":i.player, "type:": i.game_type} for i in mapp_move]  
            return jsonify({"status": "success","your_id":player, "avail to connect games:": result_con, "avail to move games:": result_move}), 200
        except KeyError as e:
            return jsonify({"status": "error", "message":  f"Json invalid need: {str(e)}"}), 400
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500


    @bp.post('/games/join')
    @auth.login_required
    def join_game():
        try: 
            player = g.user_id
            game = repos_service.get_one_avail_game(player)
            if game is None:
                return jsonify({"status": "error1", "message": f"No avail game"}), 400
            game.player_2.id,game.state = player,GameState.TURN
            result = repos_service.save_current_game(game)
            return jsonify({"status": "success","your_id":player, "You connect to game. id: ": WebMapper.domain_to_web(result).id}), 200
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        
    @bp.post('/games/<uuid:game_id>/join')
    @auth.login_required
    def join_game_id(game_id):
        try: 
            player = g.user_id
            game_db = repos_service.get_by_id(game_id)
            if game_db is None:
                return jsonify({"status": "error1", "message": f"No game id:{game_id}"}), 400
            checkgame = GameWeb(id=game_db.id,player=game_db.player_1.id,player_2=game_db.player_2.id,player_curr=game_db.player_curr,game_type=game_db.type,game_status=game_db.state,board=None)
            if checkgame.player == player:
                return jsonify({"status": "error4", "message": f"This game created by you id:{checkgame.id}"}), 400
            if checkgame.player_2 == player:
                return jsonify({"status": "error4", "message": f"You already coneccted to this game like 2nd player id:{checkgame.id}"}), 400
            if checkgame.game_status != GameState.WHAIT:
                return jsonify({"status": "error2", "message": f"You cant connect.Game status none wait. id:{checkgame.id}"}), 400
            if checkgame.game_type != GameType.PVP:
                return jsonify({"status": "error3", "message": f"This PVE game id:{checkgame.id}"}), 400
            game_db.player_2.id,game_db.state = player,GameState.TURN
            result = repos_service.save_current_game(game_db)
            return jsonify({"status": "success","your_id":player, "You connect to game. id: ": WebMapper.domain_to_web(result).id}), 200
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500

        
    @bp.get('/games/<uuid:game_id>')
    @auth.login_required
    def game_get(game_id):
        try: 
            game_db = repos_service.get_by_id(game_id)
            if game_db is None:
                return jsonify({"status": "error1", "message": f"No game game_id:{game_id}"}), 400
            if game_db.id != game_id:
                return jsonify({"status": "error2", "message": f"URL:id not eq game_id:{game_id}"}), 400
            answer = WebMapper.domain_to_web(game_db)
            
            return jsonify({"status": "success", "game_id": answer.id, "player_1_id:": answer.player, "player_2_id:":answer.player_2, 
                            "curr player:": answer.player_curr,
                            "game status:":answer.game_status, "game type:": answer.game_type, "game board:":answer.board.matrix,}), 200 
        except KeyError as e:
            return jsonify({"status": "error", "message":  f"Json invalid need: {str(e)}."}), 400
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500


    @bp.get('/users/<uuid:user_id>')
    @auth.login_required
    def user_get(user_id):
        try: 
            user = user_service.find_user_id(user_id)
            if user is None:
                return jsonify({"status": "error1", "message": f"No user user_id:{user_id}"}), 400
            user_anwer = WebMapper.user_domain_to_web(user)
            return jsonify({"status": "success", "player_id": user_anwer.id, "player_name": user_anwer.login}), 200 
        except DataError as e:
            return jsonify({"status": "fail","info": str(e)}), 500
        except DatabaseError as e:
            return jsonify({"status": "fail","info": str(e)}), 500