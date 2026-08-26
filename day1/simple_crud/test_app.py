import unittest
import json
from app import app, store

class SimpleCRUDTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        # Reset store
        store._data = {}
        store._next_id = 1

    def test_crud_flow(self):
        # 1. Create item
        res = self.app.post('/items', data=json.dumps({"name": "Laptop", "price": 1200}), content_type='application/json')
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertEqual(data["id"], 1)
        self.assertEqual(data["name"], "Laptop")

        # 2. Get all items
        res = self.app.get('/items')
        self.assertEqual(res.status_code, 200)
        items = res.get_json()
        self.assertEqual(len(items), 1)

        # 3. Get single item
        res = self.app.get('/items/1')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json()["name"], "Laptop")

        # 4. Update item
        res = self.app.put('/items/1', data=json.dumps({"name": "Gaming Laptop", "price": 1500}), content_type='application/json')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json()["name"], "Gaming Laptop")

        # 5. Delete item
        res = self.app.delete('/items/1')
        self.assertEqual(res.status_code, 204)

        # 6. Verify non-existent item returns 404
        res = self.app.get('/items/1')
        self.assertEqual(res.status_code, 404)

if __name__ == '__main__':
    unittest.main()
