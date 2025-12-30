import React, { useState, useEffect } from 'react';
import styles from './styles.module.css';
import { v4 as uuidv4 } from 'uuid';

interface Message {
    sender: 'user' | 'bot';
    content: string;
    translation?: string;
}

const Chatbot = () => {
    const [isOpen, setIsOpen] = useState(false);
    const [messages, setMessages] = useState<Message[]>([]);
    const [input, setInput] = useState('');
    const [sessionId, setSessionId] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const [language, setLanguage] = useState('en');

    useEffect(() => {
        if (isOpen && !sessionId) {
            setSessionId(uuidv4());
        }
    }, [isOpen, sessionId]);

    const toggleChat = () => setIsOpen(!isOpen);

    const translateText = async (text: string, targetLang: string): Promise<string> => {
        if (targetLang === 'en') {
            return text;
        }
        // Use a publicly available Google Translate proxy for the hackathon
        try {
            const response = await fetch(`https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=${targetLang}&dt=t&q=${encodeURIComponent(text)}`);
            if (!response.ok) {
                throw new Error('Translation API fetch failed');
            }
            const data = await response.json();
            const translated = data[0]?.map((item: any) => item[0]).join('') || '';
            return translated || text;
        } catch (error) {
            console.error('Translation error:', error);
            return text; // Fallback to original text
        }
    };

    const toggleLanguage = async () => {
        const newLang = language === 'en' ? 'ur' : 'en';
        setLanguage(newLang);

        if (newLang === 'ur') {
            setIsLoading(true);
            const translatedMessages = await Promise.all(
                messages.map(async (msg) => {
                    if (msg.sender === 'bot' && !msg.translation) {
                        return { ...msg, translation: await translateText(msg.content, 'ur') };
                    }
                    return msg;
                })
            );
            setMessages(translatedMessages);
            setIsLoading(false);
        }
    };

    const handleSend = async () => {
        if (!input.trim() || isLoading) return;

        const currentInput = input;
        const userMessage: Message = { sender: 'user', content: currentInput };
        setMessages(prev => [...prev, userMessage]);
        setInput('');
        setIsLoading(true);

        try {
            const response = await fetch('http://127.0.0.1:8000/api/v1/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    query: currentInput,
                    session_id: sessionId || 'debug-session',
                }),
            });

            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            
            const data = await response.json();

            let botContent = '';
            if (data && data.answer) botContent = data.answer;
            else if (data && data.response) botContent = data.response;
            else if (data && data.result) botContent = data.result;
            else if (data && data.message) botContent = data.message;
            else botContent = 'Could not parse a meaningful response.';

            const botMessage: Message = {
                sender: 'bot',
                content: botContent,
            };

            if (language === 'ur') {
                botMessage.translation = await translateText(botContent, 'ur');
            }

            setMessages(prev => [...prev, botMessage]);

        } catch (error) {
            console.error('Chatbot fetch error:', error);
            const errorMsg: Message = {
                sender: 'bot',
                content: 'Sorry, I am having trouble connecting. Please try again later.',
            };
            setMessages(prev => [...prev, errorMsg]);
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
                <h2>RAG Chatbot</h2>
                <button onClick={toggleLanguage} className={styles.langToggle}>
                    {language === 'en' ? 'اردو' : 'English'}
                </button>
                <button onClick={toggleChat} className={styles.closeButton}>Close</button>
            </div>
            <div className={styles.messageList}>
                {messages.map((msg, index) => (
                    <div key={index} className={`${styles.message} ${styles[msg.sender]}`}>
                        {language === 'ur' && msg.translation ? msg.translation : msg.content}
                    </div>
                ))}
                {isLoading && <div className={`${styles.message} ${styles.bot}`}>Thinking...</div>}
            </div>
            <div className={styles.chatInput}>
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                    placeholder="Ask about ROS 2..."
                />
                <button onClick={handleSend} disabled={isLoading}>Send</button>
            </div>
        </div>
    );
};

export default Chatbot;