const socket = io()

function sendMessage() {

    const username =
        document.getElementById("username").value

    const message =
        document.getElementById("message").value

    if (username === "" || message === "") {

        return
    }

    socket.emit(
        "send_message",
        {
            username: username,
            message: message
        }
    )

    document.getElementById("message").value = ""
}


socket.on(
    "receive_message",
    function(data) {

        const messages =
            document.getElementById("messages")

        const div =
            document.createElement("div")

        div.innerHTML =
            `<strong>${data.username}:</strong> ${data.message}`

        messages.appendChild(div)
    }
)