const pay_buttons = document.getElementsByClassName("pay_order_session")

for (let i = 0; i < pay_buttons.length; i++){
    const StripeBudKey = document.getElementsByClassName("stripe_session")[i].getAttribute("data-Stripe_Publish_Key")
    const url_request = document.getElementsByClassName("stripe_session")[i].getAttribute("data-url_request")
    const stripe = Stripe(StripeBudKey)
    pay_buttons[i].addEventListener("click", function(event) {
        event.preventDefault()
        fetch(url_request, {
            method: "GET",
            headers: {
                'Content-Type': 'application/json', 
                }
            }
        )
        .then(
            response => response.json()
        )
        .then(
            session => stripe.redirectToCheckout({sessionId: session.sessionId})
    )
    })
}