import io, pytest
from conftest import make_user
from synth import make_recording, to_csv

P = "/api/v1"


def test_health(client):
    assert client.get("/health").json() == {"status": "ok", "database": "ok"}


def test_auth_flow_and_refresh_rotation(client):
    h, tok = make_user(client, "a1@t.example.com")
    assert client.get(f"{P}/auth/me", headers=h).json()["role"] == "customer"
    r = client.post(f"{P}/auth/refresh", json={"refresh_token": tok["refresh_token"]})
    assert r.status_code == 200
    # reuse of rotated token is rejected and revokes the family
    assert client.post(f"{P}/auth/refresh", json={"refresh_token": tok["refresh_token"]}).status_code == 401
    assert client.post(f"{P}/auth/refresh", json={"refresh_token": r.json()["refresh_token"]}).status_code == 401


def test_bad_login_localized(client):
    make_user(client, "a2@t.example.com")
    r = client.post(f"{P}/auth/login", json={"email": "a2@t.example.com", "password": "wrong-password-x"}, headers={"Accept-Language": "en"})
    assert r.status_code == 401 and r.json()["error"]["code"] == "invalid_credentials"
    ar = client.post(f"{P}/auth/login", json={"email": "a2@t.example.com", "password": "wrong-password-x"}, headers={"Accept-Language": "ar-EG"})
    assert "غير صحيحة" in ar.json()["error"]["message"]


def test_weak_password_and_duplicate(client):
    assert client.post(f"{P}/auth/register", json={"email": "x@t.example.com", "password": "short", "full_name": "x"}).status_code == 422
    make_user(client, "dup@t.example.com")
    assert client.post(f"{P}/auth/register", json={"email": "dup@t.example.com", "password": "correct-horse-battery", "full_name": "x"}).status_code == 409


def test_unauthenticated_and_forbidden(client):
    assert client.get(f"{P}/users").status_code == 401
    h, _ = make_user(client, "a3@t.example.com")
    assert client.get(f"{P}/users", headers=h).status_code == 403
    assert client.get(f"{P}/lab/datasets", headers=h).status_code == 403
    assert client.get(f"{P}/kpis", headers=h).status_code == 403
    assert client.get(f"{P}/auth/me", headers={"Authorization": "Bearer garbage"}).status_code == 401


def test_catalog_visibility_and_purchasable_rule(client, admin):
    assert client.get(f"{P}/products/satr-hip").status_code == 404           # seeded unpublished
    assert client.get(f"{P}/products").json()["meta"]["total"] == 0
    r = client.patch(f"{P}/products/satr-hip", json={"is_published": True}, headers=admin)
    assert r.status_code == 200
    d = client.get(f"{P}/products/satr-hip?lang=en").json()["data"]
    assert d["maturity"] == "prototype" and d["is_purchasable"] is False
    assert any(c["bom_id"] == "A01" and c["status"] == "ENGINEERING_HOLD" and not c["is_purchasable"] for c in d["components"])
    assert client.get(f"{P}/products/satr-hip?lang=ar").json()["data"]["name"] == "ساتر هيب"
    bad = client.patch(f"{P}/products/satr-hip", json={"is_purchasable": True}, headers=admin)
    assert bad.status_code == 422                                              # prototype cannot be sold
    assert client.get(f"{P}/products/satr-hip").json()["data"]["is_purchasable"] is False


def test_media_upload_validation(client, admin):
    png = b"\x89PNG\r\n\x1a\n" + b"0" * 32
    ok = client.post(f"{P}/products/satr-hip/media", headers=admin, files={"file": ("a.png", png, "image/png")}, data={"alt_en": "x"})
    assert ok.status_code == 201
    fetched = client.get(ok.json()["data"]["url"])
    assert fetched.status_code == 200 and fetched.headers["x-content-type-options"] == "nosniff"
    assert client.post(f"{P}/products/satr-hip/media", headers=admin, files={"file": ("a.png", b"not a png", "image/png")}).status_code == 415
    assert client.post(f"{P}/products/satr-hip/media", headers=admin, files={"file": ("a.exe", b"MZ", "application/x-msdownload")}).status_code == 415
    h, _ = make_user(client, "media@t.example.com")
    assert client.post(f"{P}/products/satr-hip/media", headers=h, files={"file": ("a.png", png, "image/png")}).status_code == 403


def _sample(t):
    return {"timestamp_ms": t, "ax_g": 0, "ay_g": 0, "az_g": 1, "gx_dps": 0, "gy_dps": 0, "gz_dps": 0}


def test_device_telemetry_isolation_and_online_semantics(client):
    h, _ = make_user(client, "owner@t.example.com"); h2, _ = make_user(client, "other@t.example.com")
    r = client.post(f"{P}/devices", headers=h, json={"serial": "SATR-0001", "product_slug": "satr-hip"})
    assert r.status_code == 201
    dev = r.json()["data"]; key = dev["device_key"]; did = dev["id"]
    assert dev["connectivity"] == "offline"
    kh = {"X-Device-Key": key}
    body = {"session_id": "s1", "source_mode": "SIMULATED", "samples": [_sample(0), _sample(10)]}
    assert client.post(f"{P}/devices/{did}/telemetry", json=body).status_code == 401
    assert client.post(f"{P}/devices/{did}/telemetry", json=body, headers={"X-Device-Key": "bad"}).status_code == 401
    assert client.post(f"{P}/devices/{did}/telemetry", json=body, headers=kh).json()["accepted"] == 2
    assert client.post(f"{P}/devices/{did}/telemetry", json=body, headers=kh).json() == {"accepted": 0, "duplicates_skipped": 2}
    assert client.get(f"{P}/devices/{did}", headers=h).json()["data"]["connectivity"] == "offline"   # SIMULATED never online
    live = {**body, "session_id": "s2", "source_mode": "LIVE"}
    client.post(f"{P}/devices/{did}/telemetry", json=live, headers=kh)
    assert client.get(f"{P}/devices/{did}", headers=h).json()["data"]["connectivity"] == "online"
    assert client.get(f"{P}/devices/{did}", headers=h2).status_code == 404                              # other customer
    assert client.get(f"{P}/devices/{did}/telemetry?source_mode=SIMULATED", headers=h).json()["meta"]["total"] == 2
    import json as _json
    raw = _json.dumps({**body, "samples": [{**_sample(1), "ax_g": float("nan")}]}, allow_nan=True)  # emits literal NaN
    assert client.post(f"{P}/devices/{did}/telemetry", headers={**kh, "Content-Type": "application/json"}, content=raw).status_code in (422, 400)


def test_caregiver_requires_explicit_grant(client):
    h, _ = make_user(client, "o2@t.example.com"); c, _ = make_user(client, "cg@t.example.com", role="caregiver")
    did = client.post(f"{P}/devices", headers=h, json={"serial": "SATR-0002", "product_slug": "satr-hip"}).json()["data"]["id"]
    assert client.get(f"{P}/devices/{did}", headers=c).status_code == 404
    g = client.post(f"{P}/devices/{did}/grants", headers=h, json={"caregiver_email": "cg@t.example.com"})
    assert g.status_code == 201
    assert client.get(f"{P}/devices/{did}", headers=c).status_code == 200
    assert client.delete(f"{P}/devices/{did}/grants/{g.json()['data']['id']}", headers=h).status_code == 204
    assert client.get(f"{P}/devices/{did}", headers=c).status_code == 404


def _upload(client, h, name, df, origin="SIMULATED", **extra):
    return client.post(f"{P}/lab/datasets", headers=h, files={"file": (f"{name}.csv", to_csv(df), "text/csv")},
                       data={"name": name, "origin": origin, "expected_rate_hz": "100", **extra})


def test_lab_end_to_end(client):
    h, _ = make_user(client, "ml@t.example.com", role="ml_engineer")
    up = _upload(client, h, "sim-a", make_recording(impact_at=(5.0, 14.0)))
    assert up.status_code == 201 and up.json()["data"]["status"] == "ACCEPTED"
    dv = up.json()["data"]
    assert _upload(client, h, "sim-a", make_recording(), origin="REAL").status_code == 409            # no origin mixing
    bad = _upload(client, h, "bad", make_recording().drop(columns=["gz_dps"]))
    assert bad.json()["data"]["status"] == "REJECTED"
    sig = client.get(f"{P}/lab/datasets/{dv['dataset_id']}/versions/1/signal?max_points=200&lowpass_hz=10", headers=h).json()["data"]
    assert sig["origin"] == "SIMULATED" and sig["filtered"] and len(sig["series"]["t_ms"]) <= 200
    alg = client.get(f"{P}/lab/algorithms", headers=h).json()["data"][0]
    assert alg["key"] == "threshold_impact" and alg["executable"]
    avid = alg["versions"][0]["id"]
    ex = client.post(f"{P}/lab/experiments", headers=h, json={"dataset_version_id": dv["id"], "algorithm_version_id": avid, "positive_labels": ["1"]})
    assert ex.status_code == 201
    res = ex.json()["data"]
    assert res["status"] == "completed" and res["result"]["metrics_status"] == "AVAILABLE" and res["result"]["event_count"] == 2
    assert res["result"]["data_origin"] == "SIMULATED"
    nolab = _upload(client, h, "sim-nolabel", make_recording(labels=False)).json()["data"]
    r2 = client.post(f"{P}/lab/experiments", headers=h, json={"dataset_version_id": nolab["id"], "algorithm_version_id": avid}).json()["data"]
    assert r2["result"]["metrics_status"] == "UNAVAILABLE" and r2["result"]["metrics"] is None
    assert client.post(f"{P}/lab/experiments", headers=h, json={"dataset_version_id": bad.json()["data"]["id"], "algorithm_version_id": avid}).status_code == 409
    assert client.post(f"{P}/lab/experiments", headers=h, json={"dataset_version_id": dv["id"], "algorithm_version_id": avid, "params": {"impact_smv_g": 99}}).status_code == 422
    cmp_ = client.get(f"{P}/lab/experiments/compare?ids={res['id']},{r2['id']}", headers=h).json()
    assert cmp_["warnings"]
    # registered-but-not-executable algorithm
    client.post(f"{P}/lab/algorithms", headers=h, json={"key": "future_cnn", "name": "CNN", "processing_type": "deep_learning"})
    v = client.post(f"{P}/lab/algorithms/future_cnn/versions", headers=h, json={"version": "0.1"}).json()["data"]["versions"][0]["id"]
    assert client.post(f"{P}/lab/experiments", headers=h, json={"dataset_version_id": dv["id"], "algorithm_version_id": v}).status_code == 422


def test_kpis_truthful(client, admin):
    d = {k["key"]: k for k in client.get(f"{P}/kpis", headers=admin).json()["data"]["kpis"]}
    assert d["revenue_total"]["status"] == "UNAVAILABLE" and d["revenue_total"]["value"] is None
    assert d["products_purchasable"]["value"] == 0
    assert d["devices_registered"]["value"] >= 2
    assert d["datasets_total"]["value"] >= 1
    assert d["products_total"]["formula"] and d["products_total"]["data_source"]
    csv_ = client.get(f"{P}/reports/kpis.csv", headers=admin)
    assert csv_.status_code == 200 and b"revenue_total" in csv_.content


def test_role_management_guards(client, admin):
    h, _ = make_user(client, "pm@t.example.com")
    uid = client.get(f"{P}/auth/me", headers=h).json()["id"]
    assert client.patch(f"{P}/users/{uid}/role", headers=h, json={"role": "super_admin"}).status_code == 403
    assert client.patch(f"{P}/users/{uid}/role", headers=admin, json={"role": "product_manager"}).status_code == 200
    assert client.patch(f"{P}/users/{uid}/role", headers=admin, json={"role": "nonsense"}).status_code == 422


def test_no_actuation_routes(client):
    from app.main import app
    bad = ("inflat", "pump", "valve", "cartridge", "deploy", "actuat", "fire")
    assert [r.path for r in app.routes if any(b in r.path.lower() for b in bad)] == []
