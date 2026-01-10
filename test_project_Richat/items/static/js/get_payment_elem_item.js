const stripeObj = Stripe(document.getElementById("pay_item").getAttribute("data-Stripe_Publish_Key"))
const url = document.getElementById("payment-element").getAttribute("data-url_request")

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
        paymentElement.mount("#payment-element")
        const form = document.getElementById('pay_item');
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