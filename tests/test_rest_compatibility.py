import pytest

from bonsai_web_api import create_app


@pytest.mark.parametrize('request_data', (
    {'json': {'value': 'test'}},
    {'data': {'value': 'test'}},
    {'data': '{', 'content_type': 'application/json'},
))
def test_lca_request_accepts_json_and_form_data(request_data):
    app = create_app({'TESTING': True})

    response = app.test_client().post('/rest/lca_request', **request_data)

    assert response.status_code == 200
    assert response.data == b'OK'
