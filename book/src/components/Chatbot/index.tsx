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

    const currentInput = input;

    const userMessage = { sender: 'user', content: currentInput };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
        const response = await fetch('http://127.0.0.1:8000/api/v1/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                query: currentInput,
                session_id: sessionId || 'debug-session',
            }),
        });

        // 🔴 IMPORTANT: handle non-200 properly
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        // 🔴 Read response ONCE
        const text = await response.text();
        console.log('RAW RESPONSE:', text);

        const data = JSON.parse(text);

        let botContent = '';
        if (data && data.answer) {
            botContent = data.answer;
        } else if (data && data.response) {
            botContent = data.response;
        } else if (data && data.result) {
            botContent = data.result;
        } else if (data && data.message) {
            botContent = data.message;
        } else {
            botContent = JSON.stringify(data);
        }

        const botMessage = {
            sender: 'bot',
            content: botContent,
        };

        setMessages(prev => [...prev, botMessage]);

    } catch (error) {
        console.error('Chatbot fetch error:', error);
        setMessages(prev => [
            ...prev,
            {
                sender: 'bot',
                content: 'Backend reachable but response failed. Check console.',
            },
        ]);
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