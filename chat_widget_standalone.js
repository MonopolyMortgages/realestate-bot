/**
 * AI-mortization Chat Widget - Standalone JavaScript Version
 * 
 * To use: Add this script to your Canva website's custom code section
 * Make sure to update CHAT_API_URL with your production server URL
 */

(function() {
    'use strict';

    // ============================================
    // CONFIGURATION - UPDATE THIS!
    // ============================================
    const CONFIG = {
        CHAT_API_URL: 'http://localhost:8001/api/chat',  // ⚠️ CHANGE TO YOUR PRODUCTION URL
        CLEAR_API_URL: 'http://localhost:8001/api/clear', // ⚠️ CHANGE TO YOUR PRODUCTION URL
        AUTO_OPEN: false,  // Set to true to auto-open chat on page load
        AUTO_OPEN_DELAY: 2000,  // Delay in milliseconds before auto-opening
        BUTTON_ICON: '💬',  // Change to any emoji or icon
        BUTTON_COLOR: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    };

    // ============================================
    // STYLES
    // ============================================
    const styles = `
        <style id="ai-mortization-widget-styles">
            #ai-mortization-widget {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                position: fixed;
                bottom: 20px;
                right: 20px;
                z-index: 10000;
            }
            #chat-button {
                width: 60px;
                height: 60px;
                border-radius: 50%;
                background: ${CONFIG.BUTTON_COLOR};
                border: none;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                cursor: pointer;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-size: 28px;
                transition: transform 0.3s, box-shadow 0.3s;
                position: relative;
            }
            #chat-button:hover {
                transform: scale(1.1);
                box-shadow: 0 6px 16px rgba(0, 0, 0, 0.4);
            }
            #chat-window {
                position: fixed;
                bottom: 90px;
                right: 20px;
                width: 380px;
                height: 600px;
                max-height: 80vh;
                background: white;
                border-radius: 20px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
                display: none;
                flex-direction: column;
                overflow: hidden;
                z-index: 10001;
            }
            #chat-window.open {
                display: flex;
                animation: slideUp 0.3s ease;
            }
            @keyframes slideUp {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            .chat-header {
                background: ${CONFIG.BUTTON_COLOR};
                color: white;
                padding: 20px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }
            .chat-header h3 {
                margin: 0;
                font-size: 18px;
            }
            .chat-header .close-btn {
                background: rgba(255, 255, 255, 0.2);
                border: none;
                color: white;
                width: 30px;
                height: 30px;
                border-radius: 50%;
                cursor: pointer;
                font-size: 18px;
            }
            .chat-messages {
                flex: 1;
                padding: 20px;
                overflow-y: auto;
                display: flex;
                flex-direction: column;
                gap: 15px;
                background: #f8f9fa;
            }
            .message {
                max-width: 80%;
                padding: 12px 16px;
                border-radius: 18px;
                word-wrap: break-word;
            }
            .user-message {
                background: ${CONFIG.BUTTON_COLOR};
                color: white;
                align-self: flex-end;
            }
            .bot-message {
                background: white;
                color: #333;
                align-self: flex-start;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            }
            .bot-message a {
                color: #4facfe;
                text-decoration: underline;
            }
            .typing-indicator {
                display: none;
                align-self: flex-start;
                padding: 12px 16px;
                background: white;
                border-radius: 18px;
            }
            .typing-indicator.active {
                display: flex;
            }
            .chat-input-container {
                padding: 15px;
                border-top: 1px solid #e1e5e9;
                background: white;
                display: flex;
                gap: 10px;
            }
            #chat-input {
                flex: 1;
                padding: 12px 16px;
                border: 2px solid #e1e5e9;
                border-radius: 25px;
                font-size: 14px;
                outline: none;
            }
            #send-button {
                background: ${CONFIG.BUTTON_COLOR};
                color: white;
                border: none;
                width: 44px;
                height: 44px;
                border-radius: 50%;
                cursor: pointer;
            }
            @media (max-width: 480px) {
                #chat-window {
                    width: calc(100vw - 40px);
                    right: 20px;
                    left: 20px;
                }
            }
        </style>
    `;

    // ============================================
    // HTML STRUCTURE
    // ============================================
    const widgetHTML = `
        <div id="ai-mortization-widget">
            <button id="chat-button">${CONFIG.BUTTON_ICON}</button>
            <div id="chat-window">
                <div class="chat-header">
                    <h3>🏠 AI-mortization</h3>
                    <button class="close-btn" id="close-chat">×</button>
                </div>
                <div class="chat-messages" id="chat-messages"></div>
                <div class="typing-indicator" id="typing-indicator">
                    <div class="typing-dots">
                        <span></span><span></span><span></span>
                    </div>
                </div>
                <div class="chat-input-container">
                    <input type="text" id="chat-input" placeholder="Ask about real estate...">
                    <button id="send-button">➤</button>
                </div>
            </div>
        </div>
    `;

    // ============================================
    // INITIALIZE WIDGET
    // ============================================
    function initWidget() {
        // Add styles
        if (!document.getElementById('ai-mortization-widget-styles')) {
            document.head.insertAdjacentHTML('beforeend', styles);
        }

        // Add widget HTML
        if (!document.getElementById('ai-mortization-widget')) {
            document.body.insertAdjacentHTML('beforeend', widgetHTML);
        }

        // Initialize functionality
        const sessionId = 'session_' + Math.random().toString(36).substr(2, 9);
        let isTyping = false;
        let isOpen = false;

        const chatButton = document.getElementById('chat-button');
        const chatWindow = document.getElementById('chat-window');
        const closeBtn = document.getElementById('close-chat');
        const chatInput = document.getElementById('chat-input');
        const sendButton = document.getElementById('send-button');
        const messagesDiv = document.getElementById('chat-messages');
        const typingIndicator = document.getElementById('typing-indicator');

        // Open/Close handlers
        chatButton.addEventListener('click', () => {
            isOpen ? closeChat() : openChat();
        });
        closeBtn.addEventListener('click', closeChat);

        function openChat() {
            chatWindow.classList.add('open');
            isOpen = true;
            chatInput.focus();
            if (messagesDiv.children.length === 0) {
                addMessage('Hello! I\'m AI-mortization, your real estate assistant. Ask me anything!', 'bot');
            }
        }

        function closeChat() {
            chatWindow.classList.remove('open');
            isOpen = false;
        }

        function addMessage(text, sender) {
            const div = document.createElement('div');
            div.className = `message ${sender}-message`;
            let formatted = text
                .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank">$1</a>')
                .replace(/(https?:\/\/[^\s\)<]+)/g, '<a href="$1" target="_blank">$1</a>')
                .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
                .replace(/\n\n+/g, '<br><br>')
                .replace(/\n/g, '<br>');
            div.innerHTML = formatted;
            messagesDiv.appendChild(div);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }

        function showTyping(show) {
            typingIndicator.classList.toggle('active', show);
            isTyping = show;
        }

        async function sendMessage() {
            const message = chatInput.value.trim();
            if (!message || isTyping) return;
            
            addMessage(message, 'user');
            chatInput.value = '';
            showTyping(true);
            
            try {
                const response = await fetch(CONFIG.CHAT_API_URL, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message, session_id: sessionId }),
                    signal: AbortSignal.timeout(30000)
                });
                
                const data = await response.json();
                showTyping(false);
                
                if (data.success) {
                    addMessage(data.response, 'bot');
                } else {
                    addMessage('Sorry, I encountered an error. Please try again.', 'bot');
                }
            } catch (error) {
                showTyping(false);
                addMessage('Could not connect. Please try again.', 'bot');
            }
        }

        sendButton.addEventListener('click', sendMessage);
        chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });

        // Auto-open if configured
        if (CONFIG.AUTO_OPEN) {
            setTimeout(openChat, CONFIG.AUTO_OPEN_DELAY);
        }
    }

    // Wait for DOM to be ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initWidget);
    } else {
        initWidget();
    }
})();

