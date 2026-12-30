const API_URL = "/api";

async function loadOrders() {
    const ordersList = document.getElementById("orders-list");

    try {
        const response = await fetch(`${API_URL}/orders`);

        if (!response.ok) {
            throw new Error("Unable to load orders");
        }

        const orders = await response.json();
        ordersList.innerHTML = "";

        if (orders.length === 0) {
            ordersList.innerHTML = "<p>No orders found yet.</p>";
            return;
        }

        orders.forEach(order => {
            const card = document.createElement("div");
            card.className = "product-card";
            card.style.marginBottom = "20px";

            const heading = document.createElement("h3");
            heading.textContent = `Order #${order.id}`;

            const customer = document.createElement("p");
            customer.textContent = `Customer: ${order.customer_name}`;

            const date = document.createElement("p");
            date.textContent = `Date: ${new Date(order.created_at).toLocaleString()}`;

            const status = document.createElement("p");
            status.textContent = `Status: ${order.status}`;

            const itemsHeading = document.createElement("h4");
            itemsHeading.textContent = "Products";

            const itemsList = document.createElement("ul");
            itemsList.style.paddingLeft = "20px";
            itemsList.style.margin = "15px 0";

            order.items.forEach(item => {
                const li = document.createElement("li");
                li.textContent =
                    `${item.product_name} × ${item.quantity} — ₹${Number(item.unit_price).toFixed(2)}`;
                itemsList.appendChild(li);
            });

            const total = document.createElement("h3");
            total.textContent = `Total: ₹${Number(order.total_amount).toFixed(2)}`;

            card.append(
                heading,
                customer,
                date,
                status,
                itemsHeading,
                itemsList,
                total
            );

            ordersList.appendChild(card);
        });

    } catch (error) {
        ordersList.innerHTML = "<p>Unable to load order history. Please try again later.</p>";
        console.error(error);
    }
}

loadOrders();
