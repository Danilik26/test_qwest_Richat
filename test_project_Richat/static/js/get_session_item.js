const StripeBudKey = document.getElementById("stripe_session").getAttribute("data-Stripe_Publish_Key") 
const url_request = document.getElementById("stripe_session").getAttribute("data-url_request")
const pay_button = document.getElementById("stripe_session")
const stripe = Stripe(StripeBudKey)

pay_button.addEventListener("click", function (event) {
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