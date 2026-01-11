document.getElementById("create_new_order").addEventListener("click", function(event){
    event.preventDefault()
    
    fetch(document.getElementById("create_new_order").getAttribute("data-url_respones"), {
        method: "POST",
        headers: {
                'Content-Type': 'application/json', 
                'X-CSRFToken': getCookie("csrftoken")
                },
        credentials: 'include'
        }
    )
})