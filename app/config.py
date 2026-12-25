from pydantic_settings import BaseSettings
import os

LOCAL_ENV = os.getenv('ENV')
ACCEPTABLE_ENV = ['development', 'production', 'testing']

if LOCAL_ENV not in ACCEPTABLE_ENV:
    print(f"Message:Error to set environment, use: .env. + {ACCEPTABLE_ENV} to start the application")
    exit

class Sett(BaseSettings):
    db_host: str
    db_port: str
    db_pass: str
    db_name: str
    db_user: str
    db_ssl: bool
    skey: str
    algo: str
    tkexp: int
    admu: str
    admp: str

    class Config:
        env_file = f".env.{LOCAL_ENV}"

sett = Sett()

def db_conn() -> str:

    conn_string = "".join([
        "postgresql+psycopg2://",
        sett.db_user,
        ":",
        sett.db_pass,
        "@",
        sett.db_host,
        ":",
        sett.db_port,
        "/",
        sett.db_name,
    ])

    if sett.db_ssl:
        conn_string = "".join([
            conn_string,
            "?sslmode=require"    
        ])

    return conn_string