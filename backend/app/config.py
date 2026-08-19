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

    # Файлы библиотеки и подкастов. Каталог примонтирован томом `media`:
    # пишет туда бекенд, раздаёт nginx (в разработке — сам FastAPI).
    media_root: str = "/media"
    max_book_mb: int = 100
    max_podcast_mb: int = 400
    max_cover_mb: int = 8

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


settings = Settings()
