Simple CRUD demo

## Run the Flask App:

1. Change into this folder: `cd day1/simple_crud`
2. Install dependencies: `pip install -r requirements.txt`
3. Start the app: `python app.py` (runs on `http://127.0.0.1:5000`)

## Endpoints:
- `POST /items`  (JSON body) -> `201 Created`
- `GET  /items` -> `200 OK`
- `GET  /items/<id>` -> `200 OK` (or `404 Not Found`)
- `PUT  /items/<id>` (JSON body) -> `200 OK` (or `404 Not Found`)
- `DELETE /items/<id>` -> `204 No Content` (or `404 Not Found`)

## Postman Testing:

A Postman collection is included in [`postman_collection.json`](file:///d:/apollo_ai__training/day1/simple_crud/postman_collection.json).

### How to test with Postman:
1. Open **Postman**.
2. Click **Import** (top left).
3. Select or drag-and-drop `day1/simple_crud/postman_collection.json`.
4. Ensure your Flask server is running (`python app.py`).
5. Run the requests in order or click **Run Collection** to execute all tests automatically.

### Automated Python Tests:
You can also run automated Python tests using:
```bash
python -m unittest test_app.py
```

