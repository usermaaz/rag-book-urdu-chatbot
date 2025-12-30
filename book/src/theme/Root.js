import React, { useState } from 'react';
import Chatbot from '@site/src/components/Chatbot';

// Default implementation, that you can customize
export default function Root({children}) {
  const [translatedText, setTranslatedText] = useState('');
  const [showTranslation, setShowTranslation] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const translateText = async (text, targetLang) => {
    setIsLoading(true);
    try {
      const response = await fetch(`https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=${targetLang}&dt=t&q=${encodeURIComponent(text)}`);
      if (!response.ok) {
        throw new Error('Translation API fetch failed');
      }
      const data = await response.json();
      const translated = data[0]?.map((item) => item[0]).join('') || '';
      return translated || text;
    } catch (error) {
      console.error('Translation error:', error);
      return `Translation failed: ${error.message}`;
    } finally {
        setIsLoading(false);
    }
  };

  const handleTranslateClick = async () => {
    const selectedText = window.getSelection().toString().trim();
    if (selectedText) {
      const translation = await translateText(selectedText, 'ur');
      setTranslatedText(translation);
      setShowTranslation(true);
    } else {
      alert("Please select the text you want to translate to Urdu.");
    }
  };

  return (
    <>
      {children}
      <Chatbot />
      
      <button
        onClick={handleTranslateClick}
        disabled={isLoading}
        style={{
          position: 'fixed',
          bottom: '20px',
          right: '150px',
          zIndex: 999, // Below chatbot
          padding: '10px 20px',
          backgroundColor: isLoading ? '#ccc' : '#25c2a0',
          color: 'white',
          border: 'none',
          borderRadius: '5px',
          cursor: isLoading ? 'not-allowed' : 'pointer',
          fontSize: '16px',
          boxShadow: '0 2px 5px rgba(0,0,0,0.2)'
        }}
        title="Translate Selected Text to Urdu"
      >
        {isLoading ? 'Translating...' : 'اردو'}
      </button>

      {showTranslation && (
        <div
          style={{
            position: 'fixed',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: 'rgba(0,0,0,0.5)',
            zIndex: 1001,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center'
          }}
          onClick={() => setShowTranslation(false)}
        >
          <div
            style={{
              backgroundColor: 'white',
              padding: '20px 30px',
              borderRadius: '10px',
              boxShadow: '0 4px 15px rgba(0,0,0,0.2)',
              zIndex: 1002,
              maxWidth: '600px',
              width: '90%',
              maxHeight: '80vh',
              overflowY: 'auto',
              direction: 'rtl'
            }}
            onClick={(e) => e.stopPropagation()} // Prevent closing when clicking inside modal
          >
            <h3 style={{textAlign: 'center', marginBottom: '20px'}}>Urdu Translation</h3>
            <p style={{ textAlign: 'right', fontFamily: 'Noto Nastaliq Urdu, Arial, sans-serif', fontSize: '1.3em', lineHeight: '1.8' }}>
                {translatedText}
            </p>
            <button 
              onClick={() => setShowTranslation(false)}
              style={{
                  display: 'block',
                  margin: '20px auto 0',
                  padding: '10px 25px',
                  border: 'none',
                  borderRadius: '5px',
                  backgroundColor: '#007bff',
                  color: 'white',
                  cursor: 'pointer'
              }}
            >
              Close
            </button>
          </div>
        </div>
      )}
    </>
  );
}