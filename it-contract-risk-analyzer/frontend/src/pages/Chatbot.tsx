import React, { useState } from 'react';
import ChatWindow from '../components/ChatWindow';

const Chatbot = () => {
    const [messages, setMessages] = useState([]);

    const handleSendMessage = async (message) => {
        setMessages((prevMessages) => [...prevMessages, { text: message, sender: 'user' }]);
        
        // Call the backend API to get the chatbot response
        const response = await fetch('/api/v1/chatbot', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message }),
        });
        
        const data = await response.json();
        setMessages((prevMessages) => [...prevMessages, { text: data.reply, sender: 'bot' }]);
    };

    return (
        <div className="chatbot-container">
            <h1>Contract Inquiry Chatbot</h1>
            <ChatWindow messages={messages} onSendMessage={handleSendMessage} />
        </div>
    );
};

export default Chatbot;