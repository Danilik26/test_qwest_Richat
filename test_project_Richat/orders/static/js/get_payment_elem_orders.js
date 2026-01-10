console.log()
const stripeObj = Stripe(document.getElementById("order").getAttribute("data-STRIPE_PUBLISHABLE_KEY"))
const orders = document.getElementsByClassName("one_order")

for (let order_idx = 0; order_idx < orders.length; order_idx++) {
    const url = orders[order_idx].getAttribute("data-url_to_request")
    fetch(url, {
            method: "GET",
            headers: {
            'Content-Type': 'application/json',
            },

        }
    )
    .then(
        (response) => response.json()
    )
    .then(
        (data) => {
            const clientSecret = data["ClientSecret"]
            const elements = stripeObj.elements({clientSecret})
            const paymentElement = elements.create("payment")
            const elem = document.getElementsByClassName("pay-element")[order_idx]
            paymentElement.mount(elem)
            const form = document.getElementsByClassName('payment')[order_idx];
            form.addEventListener('click', async (e) => {
            e.preventDefault();
            const { error } = await stripeObj.confirmPayment({
                elements,
                confirmParams: {
                    // URL, куда Stripe перенаправит пользователя после оплаты
                    return_url: 'http://127.0.0.1:8000/',
                },
            });

            if (error) {
                // Показать ошибку клиенту
                document.getElementById('payment-status').innerText = error.message;
            }
        })
    })
}