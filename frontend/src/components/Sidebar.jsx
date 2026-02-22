export default function Sidebar({ activeTab, setActiveTab, userName, setUserName }) {
    return (
        <aside className="sidebar">
            <div className="sidebar-logo">
                <div className="logo-icon">🧠</div>
                <span className="logo-text">Virtual<br />Psychology</span>
            </div>

            <div className="user-field">
                <label htmlFor="userName" className="field-label">Your name</label>
                <input
                    id="userName"
                    className="name-input"
                    value={userName}
                    onChange={(e) => setUserName(e.target.value)}
                    placeholder="Friend"
                    maxLength={30}
                />
            </div>

            <nav className="sidebar-nav">
                <button
                    className={`nav-item ${activeTab === 'chat' ? 'nav-active' : ''}`}
                    onClick={() => setActiveTab('chat')}
                    aria-label="Chat with Aria"
                >
                    <span className="nav-icon">💬</span>
                    <span>Chat with Aria</span>
                </button>
                <button
                    className={`nav-item ${activeTab === 'dashboard' ? 'nav-active' : ''}`}
                    onClick={() => setActiveTab('dashboard')}
                    aria-label="Mood Dashboard"
                >
                    <span className="nav-icon">📊</span>
                    <span>Mood Dashboard</span>
                </button>
            </nav>

            <div className="sidebar-footer">
                <div className="crisis-quick">
                    <p className="crisis-title">🆘 Crisis Helplines</p>
                    <a href="tel:1122" className="crisis-link">🇵🇰 Emergency: 1122</a>
                    <a href="tel:03174288665" className="crisis-link">Umang: 0317-4288665</a>
                    <a href="https://www.befrienders.org" target="_blank" rel="noreferrer" className="crisis-link">
                        Befrienders Worldwide ↗
                    </a>
                </div>
                <p className="footer-disclaimer">
                    ⚠️ Not a licensed medical service. Always consult a professional.
                </p>
            </div>
        </aside>
    );
}
