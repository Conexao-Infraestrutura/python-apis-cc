from pydantic_settings import BaseSettings
from typing import Optional
import os

LOCAL_ENV = os.getenv('ENV')
ACCEPTABLE_ENV = ['development', 'production', 'testing']

if LOCAL_ENV in ACCEPTABLE_ENV:

    class Sett(BaseSettings):
        db_host: str
        db_port: str
        db_pass: str
        db_name: str
        db_user: str
        skey: str
        algo: str
        tkexp: int
        admu: str
        admp: str

        class Config:
            env_file = f".env.{LOCAL_ENV}"

    sett = Sett()

else:
    print(f"Message:Error to set environment, use: .env. + {ACCEPTABLE_ENV} to start the application")