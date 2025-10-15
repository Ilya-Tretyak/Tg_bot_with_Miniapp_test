document.addEventListener("DOMContentLoaded", () => {
    const products = document.querySelectorAll(".product");

    products.forEach((product, index) => {
        setTimeout(() => {
            product.style.opacity = 1;
            product.style.transform = "translateY(0)";

            const buttons = product.querySelectorAll(".btn");
            buttons.forEach((btn, btnIndex) => {
                setTimeout(() => {
                    btn.style.opacity = 1;
                    btn.style.transform = "translateY(0)";
                }, btnIndex * 150);
            });
        }, index * 150);
    });
});
