from abc import ABC,abstractmethod
from domain.model.user import User
from uuid import UUID



# class IFUserRepositoryService(ABC):
#     @abstractmethod
#     def get_user(self, user: SignUpRequest) -> bool:
#         """зарегистрировать пользователя"""
#         pass

#     @abstractmethod
#     def save_user(self, basecode: str) -> UUID | None:
#         """Получить uuid пользователя"""
#         pass

class IFUserService(ABC):
    @abstractmethod
    def save_user(self, user: User) -> User:
        """зарегистрировать пользователя"""
        pass

    @abstractmethod
    def get_user(self, login: str) -> User | None:
        """Получить uuid пользователя по логину"""
        pass

    @abstractmethod
    def get_user_id(self, user_id: UUID) -> str | None:
        """Получить юзера по айди"""
        pass