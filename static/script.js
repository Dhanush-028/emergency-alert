function sendAlert() {
    navigator.geolocation.getCurrentPosition(position => {

        const data = {
            name: document.getElementById("name").value,
            emergency: document.getElementById("emergency").value,
            lat: position.coords.latitude,
            lon: position.coords.longitude
        };

        fetch('/alert', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        })
        .then(response => response.json())
        .then(result => alert(result.message));
    });
}

function getHelp() {
    const problem = document.getElementById("emergency").value;

    fetch('/ai_help', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({problem})
    })
    .then(response => response.json())
    .then(result => {
        document.getElementById("aiResponse").innerText = result.reply;
    });
}
