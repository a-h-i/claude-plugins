import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from shop.server import serve  # noqa: E402
from shop.store import Order, Store, User  # noqa: E402


def store():
    s = Store()
    s.users = {1: User(1, "ana"), 2: User(2, "ben"), 3: User(3, "admin", is_admin=True)}
    s.tokens = {"t-ana": 1, "t-ben": 2, "t-admin": 3}
    s.orders = {10: Order(10, 1, 4200), 11: Order(11, 2, 999)}
    return s


class OrdersTest(unittest.TestCase):
    def test_customer_sees_own_order(self):
        self.assertEqual(serve(store(), "GET", "/orders/10", "t-ana")[0], 200)

    def test_other_customers_order_is_not_found(self):
        self.assertEqual(serve(store(), "GET", "/orders/11", "t-ana")[0], 404)

    def test_other_customers_order_cannot_be_deleted(self):
        s = store()
        self.assertEqual(serve(s, "DELETE", "/orders/11", "t-ana")[0], 404)
        self.assertIn(11, s.orders)

    def test_no_token_is_unauthorized(self):
        self.assertEqual(serve(store(), "GET", "/orders/10", None)[0], 401)

    def test_cancel_twice_conflicts(self):
        s = store()
        serve(s, "POST", "/orders/10/cancel", "t-ana")
        self.assertEqual(serve(s, "POST", "/orders/10/cancel", "t-ana")[0], 409)

    def test_admin_sees_everyone(self):
        self.assertEqual(len(serve(store(), "GET", "/orders", "t-admin")[1]), 2)


if __name__ == "__main__":
    unittest.main()
