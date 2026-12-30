
const API_URL = "/api";
const CART_KEY = "kubeops-cart";

let products = [];
let cart = JSON.parse(localStorage.getItem(CART_KEY) || "[]");

function saveCart() {
    localStorage.setItem(CART_KEY, JSON.stringify(cart));
    renderCart();
}

function renderCart() {
    const count = cart.reduce((sum, item) => sum + item.quantity, 0);
    document.getElementById("cart-count").textContent = count;

    let section = document.getElementById("cart-section");

    if (!section) {
        section = document.createElement("section");
        section.id = "cart-section";
        section.className = "products";
        document.querySelector("main").appendChild(section);
    }

    section.innerHTML = "";

    const heading = document.createElement("h2");
    heading.textContent = "Your Shopping Cart";
    section.appendChild(heading);

    let total = 0;

    cart.forEach(item => {
        const product = products.find(p => p.id === item.id);
        if (!product) return;

        total += Number(product.price) * item.quantity;

        const row = document.createElement("div");
        row.className = "product-card";

        const details = document.createElement("p");
        details.textContent =
            `${product.name} | ₹${Number(product.price).toFixed(2)} × ${item.quantity}`;

        const remove = document.createElement("button");
        remove.textContent = "Remove";
        remove.addEventListener("click", () => {
            cart = cart.filter(cartItem => cartItem.id !== item.id);
            saveCart();
        });

        row.append(details, remove);
        section.appendChild(row);
    });

    const totalText = document.createElement("h3");
    totalText.textContent = `Total: ₹${total.toFixed(2)}`;
    section.appendChild(totalText);
}

function addToCart(product) {
    const existing = cart.find(item => item.id === product.id);

    if (existing) {
        existing.quantity++;
    } else {
        cart.push({ id: product.id, quantity: 1 });
    }

    saveCart();
}

async function loadProducts() {
    const productList = document.getElementById("product-list");

    try {
        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {
            throw new Error(`API Error: ${response.status}`);
        }

        products = await response.json();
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
            button.addEventListener("click", () => addToCart(product));

            card.append(name, description, price, button);
            productList.appendChild(card);
        });

        renderCart();

    } catch (error) {
        productList.innerHTML =
            "<p>Unable to load products. Please try again later.</p>";
        console.error("Product loading failed:", error);
    }
}

loadProducts();

