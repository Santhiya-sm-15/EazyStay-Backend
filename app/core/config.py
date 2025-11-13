from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    db_user:str
    db_name:str
    db_host:str
    db_password:str
    
    postgres_url:str
    mongo_url:str

    access_secret_key:str
    refresh_secret_key:str
    algorithm:str
    access_token_expire_minutes:int
    refresh_token_expire_days:int

    github_token:str
    github_repo_owner:str
    github_repo_name:str
    github_branch:str

    mail_username:str
    mail_password:str
    mail_from:str
    mail_port:int
    mail_server:str

    class Config:
        env_file=".env"

settings=Settings()