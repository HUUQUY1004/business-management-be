
import asyncio
import sys
from urllib.parse import urlsplit

from sqlalchemy import text

from app.core.config import settings
from app.db.session import engine


def _safe_url() -> str:
    parts = urlsplit(settings.DATABASE_URL)
    host = parts.hostname or "?"
    port = parts.port or "?"
    user = parts.username or "?"
    return f"{parts.scheme}://{user}:***@{host}:{port}{parts.path}"


async def main() -> int:
    print(f"Connecting to {_safe_url()}")
    try:
        async with engine.connect() as conn:
            version = (await conn.execute(text("select version()"))).scalar_one()
            db, usr = (
                await conn.execute(text("select current_database(), current_user"))
            ).one()
            tables = (
                await conn.execute(
                    text(
                        "select count(*) from information_schema.tables "
                        "where table_schema = 'public'"
                    )
                )
            ).scalar_one()
    except Exception as exc: 
        print(f"FAILED: {type(exc).__name__}: {exc}")
        return 1
    finally:
        await engine.dispose()

    print(f"OK  db={db} user={usr} public_tables={tables}")
    print(version)
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
