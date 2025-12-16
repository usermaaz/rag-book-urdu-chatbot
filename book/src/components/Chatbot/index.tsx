import React, { useState, useEffect } from 'react';
import styles from './styles.module.css';
import { v4 as uuidv4 } from 'uuid';

const Chatbot = () => {
    const [isOpen, setIsOpen] = useState(false);
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [sessionId, setSessionId] = useState('');
    const [isLoading, setIsLoading] = useState(false);

    useEffect(() => {
        if (isOpen && !sessionId) {
            setSessionId(uuidv4());
        }
    }, [isOpen, sessionId]);

    const toggleChat = () => setIsOpen(!isOpen);

    const handleSend = async () => {
        if (!input.trim() || isLoading) return;

        const userMessage = { sender: 'user', content: input };
        setMessages(prev => [...prev, userMessage]);
        setInput('');
        setIsLoading(true);

        try {
            const response = await fetch('http://127.0.0.1:8000/api/v1/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query: input, session_id: sessionId }),
            });

            if (response.ok) {
                const data = await response.json();
                if (data && data.answer) {
                    const botMessage = { sender: 'bot', content: data.answer };
                    setMessages(prev => [...prev, botMessage]);
                } else {
                    const errorMessage = { sender: 'bot', content: 'Received an unexpected response from the server.' };
                    setMessages(prev => [...prev, errorMessage]);
                }
            } else {
                const errorMessage = { sender: 'bot', content: `Error: ${response.status} ${response.statusText}` };
                setMessages(prev => [...prev, errorMessage]);
            }
        } catch (error) {
            console.error("Failed to fetch chat response:", error);
            const errorMessage = { sender: 'bot', content: 'Sorry, I am having trouble connecting. Please try again later.' };
            setMessages(prev => [...prev, errorMessage]);
        } finally {
            setIsLoading(false);
        }
    };

    if (!isOpen) {
        return <button className={styles.chatToggleButton} onClick={toggleChat}>Chat</button>;
    }

    return (
        <div className={styles.chatWindow}>
            <div className={styles.chatHeader}>
                <h2>Chatbot</h2>
                <button onClick={toggleChat}>Close</button>
            </div>
            <div className={styles.messageList}>
                {messages.map((msg, index) => (
                    <div key={index} className={`${styles.message} ${styles[msg.sender]}`}>
                        {msg.content}
                    </div>
                ))}
            </div>
            <div className={styles.chatInput}>
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                />
                <button onClick={handleSend}>Send</button>
            </div>
        </div>
    );
};

export default Chatbot;