def test_project_crud_and_settings(client):
    response=client.post('/api/v1/projects',json={'name':'Dub project'}); assert response.status_code==201
    p=response.json(); assert p['name']=='Dub project' and p['workspace_id']=='00000000-0000-0000-0000-000000000001'
    assert client.get('/api/v1/projects').json()[0]['project_id']==p['project_id']
    settings=client.get(f"/api/v1/projects/{p['project_id']}/settings").json(); assert settings['version']==1
    next_settings=client.patch(f"/api/v1/projects/{p['project_id']}/settings",json={'source_locale':'en','target_locales':['vi']}).json()
    assert next_settings['version']==2 and client.get(f"/api/v1/projects/{p['project_id']}/settings").json()['version']==2
    assert client.patch(f"/api/v1/projects/{p['project_id']}",json={'name':'Renamed'}).json()['revision']==2
    assert client.delete(f"/api/v1/projects/{p['project_id']}").status_code==204
    assert client.get(f"/api/v1/projects/{p['project_id']}").status_code==404

def test_health(client):
    assert client.get('/health').json()=={'status':'ok','database':'ok'}
    assert client.post('/api/v1/projects',json={'name':'   '}).status_code==422

def test_local_origin_and_host_are_restricted(client):
    assert client.get('/health',headers={'origin':'https://attacker.example'}).status_code==403
    assert client.get('/health',headers={'host':'attacker.example'}).status_code==400
