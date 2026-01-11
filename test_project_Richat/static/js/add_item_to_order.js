
document.getElementById("addToOrder").addEventListener("click", function(event){
        event.preventDefault()
        const order_id = document.getElementById("order_id").value
        const name_item = document.getElementById("addToOrderForm").getAttribute("data-item_name")

        fetch(document.getElementById("addToOrderForm").getAttribute("data-url_request")+`${name_item}/${order_id}`, {
            method: "POST",
            headers : {
                'Content-Type': 'application/json', 
                'X-CSRFToken': getCookie("csrftoken")
            },
            credentials: 'include'
        })
})