from repositories.user_repository import UserRepository
from dtos.user_dto import Company
from fastapi import Depends


class UserService:
    def __init__(self):
        self.userRepository = UserRepository()

    def register_company(self, company: Company):
        return self.userRepository.register_company(company)

    # def get_access_token(self, form_data: OAuth2PasswordRequestForm = Depends()):

    #     if not self.userRepository.is_password_correct(form_data):
    #         return {"access_token": None, type: "bearer"}

    #     access_token = self.userRepository.get_access_token(form_data)

    #     return {"access_token": access_token, "token_type": "bearer"}

    # def get_all_blogs_by_user(self, email: str):
    #     return self.userRepository.get_all_blogs_by_user(email)

    # def get_user_by_email(self, emal: str):
    #     return self.userRepository.get_user(emal)
