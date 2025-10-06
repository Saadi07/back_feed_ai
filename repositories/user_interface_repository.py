from abc import abstractmethod
from dtos.user_dto import Company
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi import Depends


class IUserRepository:
    @abstractmethod
    def register_company(self, company: Company) -> Company:
        pass

    @abstractmethod
    def create_access_token(self, data: dict, expires_delta):
        pass

    @abstractmethod
    def get_user(self, username: str):
        pass

    @abstractmethod
    def get_access_token(self, form_data: OAuth2PasswordRequestForm = Depends()):
        pass

    @abstractmethod
    def is_password_correct(
        self, form_data: OAuth2PasswordRequestForm = Depends()
    ) -> bool:
        pass

    @abstractmethod
    def get_all_blogs_by_user(self, user_id: str) -> dict:
        pass
