import { useState, useRef, useEffect } from 'react';
import ReactMarkdown from 'react-markdown';

export default function ChatWindow({ messages, onSend, isLoading }) {
    const [input, setInput] = useState('');
    const bottomRef = useRef(null);

    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages, isLoading]);

    const handleSubmit = (e) => {
        e.preventDefault();
        if (!input.trim()) return;
        onSend(input.trim());
        setInput('');
    };

    const handleKeyDown = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSubmit(e);
        }
    };

    const getEmotionEmoji = (label) => {
        const map = {
            devastated: '😢', anxious: '😰', sad: '😔',
            neutral: '😐', content: '🙂', hopeful: '😊', joyful: '😄',
        };
        return map[label] || '💙';
    };

    return (
        <div className="chat-container">
            <div className="chat-header">
                <div className="aria-avatar">A</div>
                <div>
                    <h1 className="chat-title">Aria</h1>
                    <span className="chat-subtitle">Virtual Psychology Companion</span>
                </div>
                <div className="status-dot" />
            </div>

            <div className="messages-area">
                {messages.map((msg) => (
                    <div
                        key={msg.id}
                        className={`message-wrapper ${msg.role === 'user' ? 'user-wrapper' : 'ai-wrapper'}`}
                    >
                        {msg.role === 'assistant' && (
                            <div className="avatar-small">A</div>
                        )}
                        <div className={`bubble ${msg.role === 'user' ? 'user-bubble' : msg.isCrisis ? 'crisis-bubble' : 'ai-bubble'}`}>
                            {msg.isCrisis && (
                                <div className="crisis-banner">🚨 CRISIS SUPPORT ACTIVATED</div>
                            )}
                            <ReactMarkdown>{msg.content}</ReactMarkdown>
                            {msg.disclaimer && (
                                <div className="disclaimer">{msg.disclaimer}</div>
                            )}
                            {msg.emotion && (
                                <div className="emotion-tag">
                                    {getEmotionEmoji(msg.emotion.label)} Detected: <strong>{msg.emotion.label}</strong>
                                    {msg.symptoms?.length > 0 && (
                                        <span className="symptom-tags">
                                            {msg.symptoms.map(s => (
                                                <span key={s} className="symptom-pill">{s}</span>
                                            ))}
                                        </span>
                                    )}
                                </div>
                            )}
                            <time className="timestamp">
                                {new Date(msg.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                            </time>
                        </div>
                    </div>
                ))}

                {isLoading && (
                    <div className="message-wrapper ai-wrapper">
                        <div className="avatar-small">A</div>
                        <div className="bubble ai-bubble typing-indicator">
                            <span /><span /><span />
                        </div>
                    </div>
                )}
                <div ref={bottomRef} />
            </div>

            <form className="input-area" onSubmit={handleSubmit}>
                <textarea
                    className="message-input"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={handleKeyDown}
                    placeholder="Share how you're feeling... (Shift+Enter for new line)"
                    rows={2}
                    aria-label="Message input"
                />
                <button
                    type="submit"
                    className="send-btn"
                    disabled={!input.trim() || isLoading}
                    aria-label="Send message"
                >
                    <svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20">
                        <path d="M2 21l21-9L2 3v7l15 2-15 2z" />
                    </svg>
                </button>
            </form>
        </div>
    );
}
