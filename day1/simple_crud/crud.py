class SimpleCRUD:
    """A tiny in-memory CRUD store.

    Stores items as dict values keyed by integer IDs. Intended for simple testing.
    """

    def __init__(self):
        self._data = {}
        self._next_id = 1

    def create(self, item):
        """Create an item (dict or any value). Returns the stored record with `id`."""
        item_id = self._next_id
        self._next_id += 1
        self._data[item_id] = item
        return {"id": item_id, **(item if isinstance(item, dict) else {"value": item})}

    def read(self, item_id=None):
        """Read one item by id, or all items when `item_id` is None."""
        if item_id is None:
            return [ {"id": k, **(v if isinstance(v, dict) else {"value": v})} for k, v in self._data.items() ]
        if item_id in self._data:
            v = self._data[item_id]
            return {"id": item_id, **(v if isinstance(v, dict) else {"value": v})}
        return None

    def update(self, item_id, item):
        """Update an existing item. Returns updated record or None if missing."""
        if item_id not in self._data:
            return None
        self._data[item_id] = item
        return {"id": item_id, **(item if isinstance(item, dict) else {"value": item})}

    def delete(self, item_id):
        """Delete an item. Returns True if deleted, False if not found."""
        return self._data.pop(item_id, None) is not None
