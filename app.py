import pandas as pd
import streamlit as st

from db import connect

st.set_page_config(page_title="Sales dashboard", layout="wide")
st.title("Sales dashboard")

days = st.sidebar.selectbox(
    "Period", [1, 7, 30], index=1,
    format_func=lambda d: "Last 24 hours" if d == 1 else f"Last {d} days",
)

SINCE = "created_at >= now() - %s * interval '1 day'"


def query(sql, params=None):
    with connect() as conn:
        return pd.DataFrame(conn.execute(sql, params).fetchall())


def restock(product_id):
    with connect() as conn:
        conn.execute("UPDATE products SET stock = stock + 20 WHERE id = %s", (product_id,))


@st.fragment(run_every=5)  # refreshes this part every 5 seconds
def dashboard():
    summary = query(
        f"SELECT count(*) AS orders, coalesce(sum(total), 0) AS revenue FROM orders WHERE {SINCE}",
        (days,),
    ).iloc[0]
    left, right = st.columns(2)
    left.metric("Revenue", f"₹{int(summary['revenue']):,}")
    right.metric("Orders", int(summary["orders"]))

    sales = query(
        f"SELECT created_at::date AS day, sum(total) AS revenue FROM orders "
        f"WHERE {SINCE} GROUP BY day ORDER BY day", (days,),
    )
    top = query(
        f"SELECT p.name, sum(i.quantity) AS sold FROM order_items i "
        f"JOIN products p ON p.id = i.product_id JOIN orders o ON o.id = i.order_id "
        f"WHERE o.{SINCE} GROUP BY p.name ORDER BY sold DESC LIMIT 5", (days,),
    )
    left, right = st.columns(2)
    left.subheader("Revenue by day")
    right.subheader("Top products")
    if not sales.empty:
        left.line_chart(sales, x="day", y="revenue")
        right.bar_chart(top, x="name", y="sold", horizontal=True)

    st.subheader("Recent orders")
    st.dataframe(query(
        "SELECT o.id, p.name, i.quantity, o.total FROM orders o "
        "JOIN order_items i ON i.order_id = o.id JOIN products p ON p.id = i.product_id "
        "ORDER BY o.created_at DESC LIMIT 8"), hide_index=True)

    st.subheader("Low stock")
    low = query("SELECT id, name, stock FROM products WHERE stock < 10 ORDER BY stock")
    if low.empty:
        st.success("All products have enough stock.")
    for p in low.itertuples():
        st.button(f"{p.name}: {p.stock} left. Add 20", key=p.id,
                  on_click=restock, args=(int(p.id),))


dashboard()
