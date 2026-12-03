import io

def test_import_and_delete_wav(client):
    import wave
    from io import BytesIO
    audio=BytesIO()
    with wave.open(audio,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000); w.writeframes(b'\0\0'*800)
    p=client.post('/api/v1/projects',json={'name':'Media'}).json()
    r=client.post(f"/api/v1/projects/{p['project_id']}/assets",files={'file':('tone.wav',audio.getvalue(),'audio/wav')})
    assert r.status_code==201, r.text
    asset=r.json(); assert asset['size_bytes']>0 and asset['metadata_json']['probe_status']=='python_wave'
    assert client.get(f"/api/v1/assets/{asset['asset_id']}/content").content==audio.getvalue()
    assert client.delete(f"/api/v1/assets/{asset['asset_id']}").status_code==204

def test_reject_unsupported_and_bad_content(client):
    p=client.post('/api/v1/projects',json={'name':'Media'}).json()
    assert client.post(f"/api/v1/projects/{p['project_id']}/assets",files={'file':('bad.exe',b'no','application/octet-stream')}).status_code==415
    assert client.post(f"/api/v1/projects/{p['project_id']}/assets",files={'file':('bad.wav',b'bad','audio/wav')}).status_code==415
