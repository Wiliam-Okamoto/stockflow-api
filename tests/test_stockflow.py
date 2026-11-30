from fastapi.testclient import TestClient


def get_auth_headers(client: TestClient) -> dict[str, str]:
    client.post(
        "/auth/register",
        json={
            "name": "William",
            "email": "william@example.com",
            "password": "password123",
        },
    )
    response = client.post(
        "/auth/login",
        data={
            "username": "william@example.com",
            "password": "password123",
        },
    )
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_health_check(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_products_require_authentication(client: TestClient) -> None:
    response = client.get("/products")
    assert response.status_code == 401


def test_create_and_list_product(client: TestClient) -> None:
    headers = get_auth_headers(client)

    create_res = client.post(
        "/products",
        json={
            "name": "Teclado Mecânico",
            "sku": "TEC-001",
            "quantity": 10,
            "price": 250.0,
        },
        headers=headers,
    )
    assert create_res.status_code == 201
    created = create_res.json()
    assert created["sku"] == "TEC-001"
    assert created["quantity"] == 10

    list_res = client.get("/products", headers=headers)
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1


def test_stock_movement_in_and_out(client: TestClient) -> None:
    headers = get_auth_headers(client)

    product_id = client.post(
        "/products",
        json={
            "name": "Mouse Gamer",
            "sku": "MOU-001",
            "quantity": 5,
            "price": 120.0,
        },
        headers=headers,
    ).json()["id"]

    in_res = client.post(
        f"/products/{product_id}/movements",
        json={"movement_type": "in", "quantity": 3},
        headers=headers,
    )
    assert in_res.status_code == 200
    assert in_res.json()["quantity"] == 8

    out_res = client.post(
        f"/products/{product_id}/movements",
        json={"movement_type": "out", "quantity": 4},
        headers=headers,
    )
    assert out_res.status_code == 200
    assert out_res.json()["quantity"] == 4


def test_stock_movement_blocks_insufficient_stock(client: TestClient) -> None:
    headers = get_auth_headers(client)

    product_id = client.post(
        "/products",
        json={
            "name": "Monitor 24",
            "sku": "MON-024",
            "quantity": 2,
            "price": 900.0,
        },
        headers=headers,
    ).json()["id"]

    fail_res = client.post(
        f"/products/{product_id}/movements",
        json={"movement_type": "out", "quantity": 5},
        headers=headers,
    )
    assert fail_res.status_code == 400