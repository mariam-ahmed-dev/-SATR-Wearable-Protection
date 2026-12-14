import os, sys, tempfile
_tmp = tempfile.mkdtemp()
os.environ.update(SATR_SECRET_KEY="test-secret-key-test-secret-key-0123456789", SATR_DATABASE_URL=f"sqlite:///{_tmp}/t.db",
                  SATR_STORAGE_DIR=f"{_tmp}/storage", SATR_LOGIN_RATE_LIMIT="1000")
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
import pytest
from fastapi.testclient import TestClient


@pytest.fixture(scope="session")
def client():
    from app.db.base import Base
    from app.db.session import get_engine
    import app.models  # noqa
    Base.metadata.create_all(get_engine())
    from scripts import seed
    os.environ.update(SATR_SEED_ADMIN_EMAIL="root@satr.example.com", SATR_SEED_ADMIN_PASSWORD="root-password-123456")
    seed.main()
    from app.main import app
    return TestClient(app)


def _login(client, email, pw):
    r = client.post("/api/v1/auth/login", json={"email": email, "password": pw})
    assert r.status_code == 200, r.text
    return r.json()


def make_user(client, email, role="customer", pw="correct-horse-battery"):
    from app.db.session import get_db
    from app.models import Role, User
    r = client.post("/api/v1/auth/register", json={"email": email, "password": pw, "full_name": "T"})
    assert r.status_code == 201, r.text
    if role != "customer":
        db = next(get_db()); u = db.query(User).filter_by(email=email).one()
        u.role_id = db.query(Role).filter_by(name=role).one().id; db.commit()
    tok = _login(client, email, pw)
    return {"Authorization": f"Bearer {tok['access_token']}"}, tok


@pytest.fixture(scope="session")
def admin(client):
    return {"Authorization": f"Bearer {_login(client, 'root@satr.example.com', 'root-password-123456')['access_token']}"}
