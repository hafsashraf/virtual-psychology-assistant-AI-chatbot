import { useState, useRef, useEffect } from 'react';
import './App.css';
import ChatWindow from './components/ChatWindow';
import MoodDashboard from './components/MoodDashboard';
import Sidebar from './components/Sidebar';

const SESSION_ID = `session_${Date.now()}`;

export default function App() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: 'assistant',
      content: "Hello 💙 I'm Aria, your Virtual Psychology companion. I'm here to listen without judgment. How are you feeling today?",
      emotion: null,
      timestamp: new Date().toISOString(),
    }
  ]);
  const [moodHistory, setMoodHistory] = useState([]);
  const [activeTab, setActiveTab] = useState('chat');
  const [isLoading, setIsLoading] = useState(false);
  const [userName, setUserName] = useState('Friend');

  const sendMessage = async (text) => {
    const userMsg = {
      id: Date.now(),
      role: 'user',
      content: text,
      timestamp: new Date().toISOString(),
    };
    setMessages(prev => [...prev, userMsg]);
    setIsLoading(true);

    try {
      const res = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          session_id: SESSION_ID,
          user_message: text,
          user_name: userName,
        }),
      });
      const data = await res.json();

      const aiMsg = {
        id: Date.now() + 1,
        role: 'assistant',
        content: data.ai_response,
        emotion: data.emotion,
        isCrisis: data.is_crisis,
        symptoms: data.symptoms,
        disclaimer: data.disclaimer,
        timestamp: new Date().toISOString(),
      };

      setMessages(prev => [...prev, aiMsg]);
      setMoodHistory(data.mood_history || []);
    } catch (err) {
      setMessages(prev => [
        ...prev,
        {
          id: Date.now() + 1,
          role: 'assistant',
          content: '⚠️ I\'m having trouble connecting right now. If you\'re in crisis, please call **1122** or text HOME to **741741** immediately.',
          timestamp: new Date().toISOString(),
        }
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} userName={userName} setUserName={setUserName} />
      <main className="main-content">
        {activeTab === 'chat' ? (
          <ChatWindow messages={messages} onSend={sendMessage} isLoading={isLoading} />
        ) : (
          <MoodDashboard moodHistory={moodHistory} />
        )}
      </main>
    </div>
  );
}
