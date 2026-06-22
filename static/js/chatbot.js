document.addEventListener('DOMContentLoaded', () => {
    const chatWidget = document.getElementById('chatbot-widget');
    const chatToggle = document.getElementById('chatbot-toggle');
    const chatClose = document.getElementById('chatbot-close');
    const chatInput = document.getElementById('chatbot-input');
    const chatSend = document.getElementById('chatbot-send');
    const chatMessages = document.getElementById('chatbot-messages');

    if (!chatWidget || !chatToggle || !chatClose || !chatInput || !chatSend || !chatMessages) return;

    // Toggle Chat Panel
    chatToggle.addEventListener('click', () => {
        chatWidget.classList.toggle('hidden');
        chatToggle.classList.add('scale-0'); // Hide floating button when open
        chatToggle.classList.remove('scale-100');
        setTimeout(() => chatInput.focus(), 100);
    });

    chatClose.addEventListener('click', () => {
        chatWidget.classList.add('hidden');
        chatToggle.classList.remove('scale-0'); // Show floating button when closed
        chatToggle.classList.add('scale-100');
    });

    // Send Message
    async function sendMessage() {
        const text = chatInput.value.trim();
        if (!text) return;

        // Append User Message
        appendMessage(text, 'user');
        chatInput.value = '';

        // Append Typing Indicator
        const typingId = appendTypingIndicator();
        chatMessages.scrollTop = chatMessages.scrollHeight;

        try {
            const response = await fetch('/api/chatbot/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-Requested-With': 'XMLHttpRequest'
                },
                body: JSON.stringify({ message: text })
            });

            const data = await response.json();
            
            // Remove Typing Indicator
            removeTypingIndicator(typingId);

            // Append Bot Response
            if (data.reply) {
                appendMessage(data.reply, 'bot');
            } else {
                appendMessage("Sorry, I'm experiencing some automation lag. Please try again or drop a message via the Contact form!", 'bot');
            }
        } catch (error) {
            removeTypingIndicator(typingId);
            appendMessage("Unable to connect to the assistant right now. Please check your network.", 'bot');
        }

        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    chatSend.addEventListener('click', sendMessage);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    function appendMessage(text, sender) {
        const bubble = document.createElement('div');
        bubble.className = `flex ${sender === 'user' ? 'justify-end' : 'justify-start'} mb-3 animate-fade-in`;
        
        const content = document.createElement('div');
        if (sender === 'user') {
            content.className = "bg-indigo-600 text-white text-sm px-4 py-2.5 rounded-2xl rounded-tr-none max-w-[80%] shadow-lg";
            content.textContent = text;
        } else {
            content.className = "bg-white/10 text-gray-200 text-sm px-4 py-2.5 rounded-2xl rounded-tl-none max-w-[80%] border border-white/5 shadow-lg";
            content.innerHTML = text; // Safe rendering since bot output is controlled
        }
        
        bubble.appendChild(content);
        chatMessages.appendChild(bubble);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function appendTypingIndicator() {
        const id = 'typing-' + Date.now();
        const bubble = document.createElement('div');
        bubble.id = id;
        bubble.className = "flex justify-start mb-3";
        
        bubble.innerHTML = `
            <div class="bg-white/10 text-gray-400 text-sm px-4 py-3 rounded-2xl rounded-tl-none border border-white/5 flex items-center gap-1 shadow-lg">
                <span class="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0ms"></span>
                <span class="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 150ms"></span>
                <span class="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 300ms"></span>
            </div>
        `;
        
        chatMessages.appendChild(bubble);
        return id;
    }

    function removeTypingIndicator(id) {
        const indicator = document.getElementById(id);
        if (indicator) {
            indicator.remove();
        }
    }
});
