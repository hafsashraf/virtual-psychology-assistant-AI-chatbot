export default function MoodDashboard({ moodHistory }) {
    if (!moodHistory || moodHistory.length === 0) {
        return (
            <div className="dashboard-empty">
                <div className="empty-icon">📊</div>
                <h2>Mood Tracker Dashboard</h2>
                <p>Your mood journey will appear here as you chat with Aria.</p>
            </div>
        );
    }

    const scores = moodHistory.map(m => m.compound_score);
    const avg = (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(2);
    const labelCounts = moodHistory.reduce((acc, m) => {
        acc[m.label] = (acc[m.label] || 0) + 1;
        return acc;
    }, {});
    const dominant = Object.entries(labelCounts).sort((a, b) => b[1] - a[1])[0][0];

    const EMOTION_COLORS = {
        devastated: '#ef4444', anxious: '#f97316', sad: '#a78bfa',
        neutral: '#6b7280', content: '#34d399', hopeful: '#60a5fa', joyful: '#fbbf24',
    };

    // Build bar chart data
    const maxScore = Math.max(...scores.map(Math.abs), 0.1);

    return (
        <div className="dashboard">
            <h2 className="dashboard-title">📊 Mood Tracker Dashboard</h2>

            {/* Stats Row */}
            <div className="stats-row">
                <div className="stat-card">
                    <span className="stat-label">Average Mood</span>
                    <span className="stat-value" style={{ color: avg >= 0 ? '#34d399' : '#ef4444' }}>
                        {avg > 0 ? '+' : ''}{avg}
                    </span>
                </div>
                <div className="stat-card">
                    <span className="stat-label">Dominant Emotion</span>
                    <span className="stat-value" style={{ color: EMOTION_COLORS[dominant] || '#60a5fa' }}>
                        {dominant}
                    </span>
                </div>
                <div className="stat-card">
                    <span className="stat-label">Sessions Tracked</span>
                    <span className="stat-value">{moodHistory.length}</span>
                </div>
            </div>

            {/* Mood Timeline */}
            <div className="chart-container">
                <h3 className="chart-title">Mood Timeline</h3>
                <div className="bar-chart">
                    {moodHistory.map((entry, i) => {
                        const pct = Math.abs(entry.compound_score) / maxScore * 100;
                        const color = EMOTION_COLORS[entry.label] || '#60a5fa';
                        const isNeg = entry.compound_score < 0;
                        return (
                            <div key={i} className="bar-wrapper" title={`${entry.label}: ${entry.compound_score}`}>
                                <div className="bar-column">
                                    {!isNeg && (
                                        <div className="bar pos-bar" style={{ height: `${pct}%`, backgroundColor: color }} />
                                    )}
                                    <div className="bar-center-line" />
                                    {isNeg && (
                                        <div className="bar neg-bar" style={{ height: `${pct}%`, backgroundColor: color }} />
                                    )}
                                </div>
                                <span className="bar-label">{i + 1}</span>
                            </div>
                        );
                    })}
                </div>
                <div className="chart-legend">
                    <span style={{ color: '#34d399' }}>▲ Positive</span>
                    <span style={{ color: '#ef4444' }}>▼ Negative</span>
                </div>
            </div>

            {/* Emotion Distribution */}
            <div className="distribution">
                <h3 className="chart-title">Emotion Distribution</h3>
                <div className="dist-bars">
                    {Object.entries(labelCounts).map(([label, count]) => {
                        const pct = (count / moodHistory.length) * 100;
                        return (
                            <div key={label} className="dist-row">
                                <span className="dist-label">{label}</span>
                                <div className="dist-track">
                                    <div
                                        className="dist-fill"
                                        style={{ width: `${pct}%`, backgroundColor: EMOTION_COLORS[label] || '#60a5fa' }}
                                    />
                                </div>
                                <span className="dist-pct">{Math.round(pct)}%</span>
                            </div>
                        );
                    })}
                </div>
            </div>

            {/* Coping Strategies */}
            <div className="coping-section">
                <h3 className="chart-title">💡 Personalized Coping Strategies</h3>
                <div className="coping-grid">
                    {getCopingStrategies(dominant).map((tip, i) => (
                        <div key={i} className="coping-card">{tip}</div>
                    ))}
                </div>
            </div>
        </div>
    );
}

function getCopingStrategies(emotion) {
    const strategies = {
        devastated: [
            '🫂 Reach out — call someone you trust right now',
            '🧘 Try the 54321 grounding technique',
            '📞 Contact a crisis helpline if thoughts become overwhelming',
            '🛁 Take a warm shower to self-regulate',
        ],
        anxious: [
            '🌬️ Practise box breathing: 4s in, 4s hold, 4s out',
            '🚶 A 10-minute walk can reduce cortisol significantly',
            '📝 Write down your worries and "fact-check" them',
            '🎵 Listen to calming music or nature sounds',
        ],
        sad: [
            '☀️ Get natural sunlight for at least 20 minutes',
            '📓 Journal: write 3 things that went okay today',
            '🤝 Connect with a friend, even just a text',
            '🍵 Follow a simple routine: tea, stretch, fresh air',
        ],
        neutral: [
            '🌱 Check in with yourself — how are you really?',
            '🎯 Set one small meaningful goal for today',
            '🏃 Any movement helps: stretch, walk, dance',
        ],
        content: [
            '🌟 Use this energy to tackle something you\'ve been avoiding',
            '🫶 Share your positivity — check in on a friend',
        ],
        hopeful: [
            '📋 Channel this feeling into planning your next step',
            '🙏 Practise gratitude journaling',
        ],
        joyful: [
            '🎉 Celebrate this moment — joy is worth savouring',
            '🌈 Use this state to strengthen social connections',
        ],
    };
    return strategies[emotion] || strategies.neutral;
}
