from app import app 
import random 
def test_home() : 
    r = app.test_client().get('/')
    assert r.status_code == 200 
