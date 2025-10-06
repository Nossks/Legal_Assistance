const messagesDiv = document.getElementById('messages');
const queryInput = document.getElementById('query');
const sendButton = document.getElementById('send');

function appendMessage(sender, text) {
    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message');
    msgDiv.innerHTML = `<span class="${sender}">${sender}:</span> ${text}`;
    messagesDiv.appendChild(msgDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

sendButton.addEventListener('click', () => {
    const query = queryInput.value.trim();
    if (!query) return;

    appendMessage('user', query);
    queryInput.value = '';

    fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: `query=${encodeURIComponent(query)}`
    })
    .then(response => response.json())
    .then(data => {
        if(data.response){
            appendMessage('bot', data.response);
        } else {
            appendMessage('bot', 'Error: No response from server.');
        }
    })
    .catch(err => appendMessage('bot', 'Error: ' + err));
});

queryInput.addEventListener('keypress', (e) => {
    if(e.key === 'Enter') sendButton.click();
});
