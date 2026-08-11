from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://sarakhsi:sarakhsi-dev@localhost:5432/sarakhsi"
    admin_token: str = "dev-admin-token"
    cors_origins: str = "http://localhost:3000"

    # Почта. Пустой smtp_host выключает отправку — так работает локальная разработка.
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_starttls: bool = True
    mail_from: str = ""
    #: Куда слать уведомления о заявках. Пусто — берётся настройка contact.email.
    mail_to: str = ""

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


settings = Settings()
