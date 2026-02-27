import random
from decimal import Decimal
from sqlalchemy.orm import Session
from app.db.models.store import Store
from app.db.models.employee import Employee
from app.db.models.supplier import Supplier
from app.db.models.product import Product
from app.db.models.customer import Customer
from app.db.models.inventory import Inventory
from app.db.models.order import Order
from app.db.models.order_item import OrderItem


def seed_db(db: Session):
    # Prevent duplicate seeding
    if db.query(Store).first():
        print("Database already seeded")
        return

    # STORES
    store1 = Store(
        store_name="Downtown Store",
        owner_name="Alice Smith",
        email="alice@store.com",
        phone_number="111-111-1111",
        location="Downtown"
    )
    store2 = Store(
        store_name="Uptown Store",
        owner_name="Bob Johnson",
        email="bob@store.com",
        phone_number="222-222-2222",
        location="Uptown"
    )
    db.add_all([store1, store2])
    db.commit()

    # EMPLOYEES
    employees = [
        Employee(employee_name="John Doe", position="Cashier",
                 salary=Decimal("2000.00"), store_id=store1.store_id),
        Employee(employee_name="Jane Roe", position="Manager",
                 salary=Decimal("3000.00"), store_id=store1.store_id),
        Employee(employee_name="Mike Lee", position="Cashier",
                 salary=Decimal("2000.00"), store_id=store2.store_id),
    ]
    db.add_all(employees)
    db.commit()

    # SUPPLIERS
    sup1 = Supplier(
        supplier_name="Acme Corp",
        contact_info="contact@acme.com",
        phone_number="999-111-222"
    )
    sup2 = Supplier(
        supplier_name="Global Goods",
        contact_info="info@global.com",
        phone_number="999-222-333"
    )
    db.add_all([sup1, sup2])
    db.commit()

    # PRODUCTS 
    products = [
        Product(product_name="Laptop", price=Decimal("1000.00"), supplier_id=sup1.supplier_id),
        Product(product_name="Mouse", price=Decimal("50.00"), supplier_id=sup1.supplier_id),
        Product(product_name="Keyboard", price=Decimal("80.00"), supplier_id=sup2.supplier_id),
        Product(product_name="Monitor", price=Decimal("300.00"), supplier_id=sup2.supplier_id),
    ]
    db.add_all(products)
    db.commit()

    # CUSTOMERS 
    customers = [
        Customer(customer_name="Charlie Brown", email="charlie@domain.com", phone_number="333-111-222"),
        Customer(customer_name="Lucy Van", email="lucy@domain.com", phone_number="333-222-111"),
        Customer(customer_name="Linus Van", email="linus@domain.com", phone_number="333-333-333"),
        Customer(customer_name="Snoopy Dog", email="snoopy@domain.com", phone_number="444-444-444"),
    ]
    db.add_all(customers)
    db.commit()

    # INVENTORY 
    inventory = []
    for store in [store1, store2]:
        for product in products:
            random.seed(42)
            qty = random.randint(20, 50)
            inventory.append(
                Inventory(
                    store_id=store.store_id,
                    product_id=product.product_id,
                    quantity=qty
                )
            )
    db.add_all(inventory)
    db.commit()

    # ORDERS 
    for customer in customers:
        random.seed(42)
        for _ in range(random.randint(1, 3)):
            random.seed(42)
            store = random.choice([store1, store2])

            order = Order(
                store_id=store.store_id,
                customer_id=customer.customer_id,
                total_amount=Decimal("0.00")
            )
            db.add(order)
            db.flush()

            total = Decimal("0.00")
            order_items = []

            random.seed(42)
            selected_products = random.sample(products, k=random.randint(1, 3))

            for prod in selected_products:
                random.seed(42)
                qty = random.randint(1, 5)

                inv = db.query(Inventory).filter(
                    Inventory.store_id == store.store_id,
                    Inventory.product_id == prod.product_id
                ).first()

                if inv and inv.quantity >= qty:
                    inv.quantity -= qty

                    line_total = prod.price * Decimal(qty)
                    total += line_total

                    order_items.append(
                        OrderItem(
                            order_id=order.order_id,
                            product_id=prod.product_id,
                            quantity=qty,
                            unit_price=prod.price,
                            line_total=line_total
                        )
                    )

            order.total_amount = total
            db.add_all(order_items)

    db.commit()
    print("Full database seeded with meaningful analytics data!")