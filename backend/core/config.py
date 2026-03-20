#this file is to make python object of every env variable so that we can actually use it for our project 

from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator

class Settings(BaseSettings):
    API_PREFIX: str="/api"
    DEBUG: bool= False

    DATABASE_URL:str

    ALLOWED_ORIGINS:str= ""

    OPEN_API_KEY:str

    @field_validator("ALLOWED_ORIGINS")
    def parse_allowed_origins(cls,v:str)->List[str]:  
        return v.split(",") if v else [] 
    
#this class is inside of the setting class
    class Config:
       env_file=".env"
       env_file_encoding= "utf-8"
       case_senstive=True

settings = Settings()       
'''

    @field_validator("ALLOWED_ORIGINS")
    def parse_allowed_origins(cls,v:str)->List[str]:  
        return v.split(",") if v else [] 

convert into a list    
as the env - url can be more than one for example- https://localhost:3000, https://localhost:5137 so we have to convert it into a list because the .env file doenst allow a list
 ALLOWED_ORIGINS:str= ""--------- so it will be converted into a list 

'''

