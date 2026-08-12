from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    scraper_timeout: float=10.0
    max_retries: int=3
    retry_base_delay: float=1.0
    requests_per_second: float=2.0
    user_agent: str=(
        "ShopTrack/1.0 "
        "(Educational price monitoring Application)"
    )
    class Config:
        env_file=".env"
settings=Settings()
