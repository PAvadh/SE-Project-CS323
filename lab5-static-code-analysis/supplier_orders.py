
"""Track supplier purchase orders using an in-memory SQLite database."""

import sqlite3

CREATE_ORDERS_TABLE = """
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    supplier TEXT,
    item TEXT,
    quantity INTEGER,
    received INTEGER,
    remarks TEXT
)
"""


def create_connection():
    """Create a database connection and initialize the orders table."""
    connection = sqlite3.connect(":memory:")
    connection.execute(CREATE_ORDERS_TABLE)
    return connection


def place_order(connection, supplier, item, quantity, order_total):
    """Place an order and return the updated total quantity."""
    connection.execute(
        """
        INSERT INTO orders (supplier, item, quantity, received)
        VALUES (?, ?, ?, 0)
        """,
        (supplier, item, quantity),
    )
    return order_total + quantity


def mark_received(connection, order_id, remarks):
    """Mark an order as received and store its remarks."""
    connection.execute(
        """
        UPDATE orders
        SET received = 1, remarks = ?
        WHERE id = ?
        """,
        (remarks, order_id),
    )


def notify_warehouse(supplier):
    """Print a warehouse notification without invoking a shell."""
    print(f"Notifying warehouse about {supplier}")


def cleanup(connection):
    """Delete received orders from the database."""
    connection.execute("DELETE FROM orders WHERE received = 1")


def pending_count(connection):
    """Return the number of orders that are still pending."""
    cursor = connection.execute(
        "SELECT COUNT(*) FROM orders WHERE received = 0"
    )
    return cursor.fetchone()[0]


def main():
    """Run the sample supplier-order workflow."""
    connection = create_connection()
    order_total = 0

    try:
        order_total = place_order(
            connection, "Acme Steel", "rods", 40, order_total
        )
        order_total = place_order(
            connection, "Bolt Co", "bolts", 500, order_total
        )
        mark_received(connection, 1, "ok")
        notify_warehouse("Acme")
        print(pending_count(connection), order_total)
        cleanup(connection)
    finally:
        connection.close()


if __name__ == "__main__":
    main()
