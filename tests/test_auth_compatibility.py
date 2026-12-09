from pathlib import Path

from bonsai_web_api import create_app
from bonsai_web_api.db import get_db, init_db


def test_login_with_existing_and_new_password_hashes(tmp_path):
    app = create_app({
        'TESTING': True,
        'DATABASE': str(tmp_path / 'test.sqlite'),
    })
    with app.app_context():
        init_db()
        data = (Path(__file__).parent / 'data.sql').read_text()
        get_db().executescript(data.split(';', 1)[0] + ';')

    client = app.test_client()
    assert client.post('/auth/login', data={
        'username': 'test', 'password': 'test',
    }).status_code == 302
    assert client.post('/auth/register', data={
        'username': 'new', 'password': 'password',
    }).status_code == 302
    assert client.post('/auth/login', data={
        'username': 'new', 'password': 'password',
    }).status_code == 302
