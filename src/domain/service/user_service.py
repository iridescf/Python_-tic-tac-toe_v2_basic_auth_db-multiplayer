from domain.service.if_user import IFUserService
from domain.model.user import SignUpRequest,User
from uuid import uuid4,UUID
import bcrypt
import base64

class UserService:
    def __init__(self, user_repository: IFUserService) -> None:
        self._repository = user_repository

    def reg_user(self, data: SignUpRequest) -> bool:
        if self._repository.get_user(data.login) is None:
            pas_hash=bcrypt.hashpw(data.password.encode("utf-8"), bcrypt.gensalt()).decode('utf-8')
            user = User(id=uuid4(),login=data.login,password=pas_hash)

            self._repository.save_user(user)
            return True
        return False



    def author_user(self, basecode: str) -> UUID | None:
        decoded = base64.b64decode(basecode, validate=True).decode('utf-8')        
        login, passw = decoded.split(':')
        user = self._repository.get_user(login)
        if not user:
            return None
        if bcrypt.checkpw(passw.encode('utf-8'),user.password.encode('utf-8')):
                return user.id
        return None

    def find_user_id(self, id: UUID) -> str | None:
        user = self._repository.get_user_id(id)
        if not user:
            return None
        return user



            


