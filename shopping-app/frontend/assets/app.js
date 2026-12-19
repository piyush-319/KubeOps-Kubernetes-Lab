const API_URL = "/api";

let cartCount = 0;

async function loadProducts() {
    const productList = document.getElementById("product-list");

    try {
        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {
            throw new Error(`API Error: ${response.status}`);
        }

        const products = await response.json();

        productList.innerHTML = "";

        products.forEach(product => {
            const card = document.createElement("div");
            card.className = "product-card";

            const name = document.createElement("h3");
            name.textContent = product.name;

            const description = document.createElement("p");
            description.textContent = product.description;

            const price = document.createElement("h4");
            price.textContent = `₹${Number(product.price).toFixed(2)}`;

            const button = document.createElement("button");
            button.textContent = "Add to Cart";

            button.addEventListener("click", () => {
                cartCount++;
                document.getElementById("cart-count").textContent = cartCount;
            });

            card.append(name, description, price, button);
            productList.appendChild(card);
        });

    } catch (error) {
        productList.innerHTML = "<p>Unable to load products. Please try again later.</p>";
        console.error("Product loading failed:", error);
    }
}

loadProducts();
