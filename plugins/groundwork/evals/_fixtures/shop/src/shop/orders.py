"""Order handlers and the loader that ties an order to its customer."""
from .errors import Conflict, NotFound


def load_owned(store, user, order_id):
    order = store.orders.get(order_id)
    if order is None or (order.customer_id != user.id and not user.is_admin):
        raise NotFound(f"order {order_id} not found")
    return order


def index(store, user, body):
    return [vars(o) for o in store.orders.values() if o.customer_id == user.id or user.is_admin]


def show(store, user, order, body):
    return vars(order)


def cancel(store, user, order, body):
    if order.status != "open":
        raise Conflict(f"order {order.id} is {order.status}")
    order.status = "cancelled"
    return vars(order)


def delete(store, user, order, body):
    del store.orders[order.id]
    return {"deleted": order.id}
