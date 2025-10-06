from fastapi import HTTPException, Depends, Header
from fastapi.security import OAuth2PasswordRequestForm
from services.user_service import UserService
from dtos.user_dto import Company
from fastapi_utils.cbv import cbv
from fastapi import APIRouter
from dtos.custom_response import COMPANY_CREATED_RESPONSE
from middlewares.auth import authentication

user_controller_router = APIRouter()

@cbv(user_controller_router)
class UserController:
    def __init__(self): 
        self.userService = UserService()

    @user_controller_router.post("/register_company")
    def register_company(self, company: Company):
        try:
            usr = self.userService.register_company(company)
            if usr is not False:
                return COMPANY_CREATED_RESPONSE
            else:
                return HTTPException(status_code=422, detail="Account already exists")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # @user_controller_router.post("/login")
    # def get_access_token(self, form_data: OAuth2PasswordRequestForm = Depends()):
    #     try:
    #         access_token = self.userService.get_access_token(form_data)
    #         if access_token["access_token"] is None:
    #             raise HTTPException(status_code=401, detail="Incorrect username or password")
    #         return access_token
    #     except Exception as e:
    #         print(e)
    #         raise HTTPException(status_code=500, detail=str(e))

    
    # @user_controller_router.get("/user_details")
    # def get_user(self, user_info:str=Depends(authentication)):
    #     try:
    #         user_details = self.userService.get_user_by_email(user_info["email"])
    #         return user_details
    #     except Exception as e:
    #         raise HTTPException(status_code=500, detail=str(e))


