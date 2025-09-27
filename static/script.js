// Socket.IO connection
const socket = io();

// DOM elements
const welcomeScreen = document.getElementById('welcome-screen');
const chatInterface = document.getElementById('chat-interface');
const usernameInput = document.getElementById('username-input');
const startChatBtn = document.getElementById('start-chat-btn');
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const imageBtn = document.getElementById('image-btn');
const imageUpload = document.getElementById('image-upload');
const messagesContainer = document.getElementById('messages-container');
const statusIndicator = document.getElementById('status-indicator');
const aiInsightsBtn = document.getElementById('ai-insights-btn');
const sentimentSummaryBtn = document.getElementById('sentiment-summary-btn');
const emergencyBtn = document.getElementById('emergency-btn');

// Modal elements
const aiInsightsModal = document.getElementById('ai-insights-modal');
const sentimentModal = document.getElementById('sentiment-modal');
const emergencyModal = document.getElementById('emergency-modal');
const aiInsightsContent = document.getElementById('ai-insights-content');
const sentimentContent = document.getElementById('sentiment-content');
const closeAiInsightsModal = document.getElementById('close-ai-insights-modal');
const closeSentimentModal = document.getElementById('close-sentiment-modal');
const closeEmergencyModal = document.getElementById('close-emergency-modal');

// Debug: Check if critical elements are found
console.log('Critical DOM Elements:');
console.log('messageInput:', messageInput);
console.log('sendBtn:', sendBtn);
console.log('messagesContainer:', messagesContainer);
console.log('startChatBtn:', startChatBtn);

// State
let isConnected = false;
let currentUsername = '';

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
    setupMessageInput();
});

function initializeEventListeners() {
    // Start chat button
    startChatBtn.addEventListener('click', startChat);
    
    // Enter key in username input
    usernameInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            startChat();
        }
    });
    
    // Send message button
    sendBtn.addEventListener('click', sendMessage);
    
    // Image upload button
    imageBtn.addEventListener('click', function() {
        imageUpload.click();
    });
    
    // Image upload handler
    imageUpload.addEventListener('change', handleImageUpload);
    
    // Enter key in message input
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    // Modal controls
    aiInsightsBtn.addEventListener('click', showAiInsights);
    sentimentSummaryBtn.addEventListener('click', showSentimentSummary);
    emergencyBtn.addEventListener('click', showEmergencyModal);
    closeAiInsightsModal.addEventListener('click', hideAiInsightsModal);
    closeSentimentModal.addEventListener('click', hideSentimentModal);
    closeEmergencyModal.addEventListener('click', hideEmergencyModal);
    
    // Close modals when clicking outside
    window.addEventListener('click', function(e) {
        if (e.target === aiInsightsModal) {
            hideAiInsightsModal();
        }
        if (e.target === sentimentModal) {
            hideSentimentModal();
        }
        if (e.target === emergencyModal) {
            hideEmergencyModal();
        }
    });
}

function setupMessageInput() {
    // Auto-resize textarea
    messageInput.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 120) + 'px';
    });
    
    // Enable/disable send button
    messageInput.addEventListener('input', function() {
        sendBtn.disabled = !this.value.trim();
    });
    
    // Initially disable send button
    sendBtn.disabled = true;
}

function startChat() {
    const username = usernameInput.value.trim() || 'Anonymous';
    currentUsername = username;
    
    // Hide welcome screen and show chat interface
    welcomeScreen.style.display = 'none';
    chatInterface.style.display = 'flex';
    
    // Join chat
    socket.emit('join', { username: username });
    
    // Focus on message input
    messageInput.focus();
}

// Original sendMessage function removed - using enhanced version below

function addMessage(text, sender, username = '') {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    
    if (sender === 'user') {
        avatarDiv.innerHTML = '<i class="fas fa-user"></i>';
    } else {
        avatarDiv.innerHTML = '<i class="fas fa-robot"></i>';
    }
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';
    textDiv.textContent = text;
    
    const timeDiv = document.createElement('div');
    timeDiv.className = 'message-time';
    timeDiv.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    
    contentDiv.appendChild(textDiv);
    contentDiv.appendChild(timeDiv);
    
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);
    
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

// Original addBotMessage function removed - using enhanced version below

function formatMessage(text) {
    // Convert line breaks to HTML
    return text.replace(/\n/g, '<br>');
}

function scrollToBottom() {
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function showSentimentSummary() {
    sentimentModal.style.display = 'block';
    sentimentContent.innerHTML = `
        <div class="loading">
            <i class="fas fa-spinner fa-spin"></i>
            <p>Analyzing your conversation...</p>
        </div>
    `;
    
    socket.emit('get_sentiment_summary');
}

function hideSentimentModal() {
    sentimentModal.style.display = 'none';
}

function showEmergencyModal() {
    emergencyModal.style.display = 'block';
}

function hideEmergencyModal() {
    emergencyModal.style.display = 'none';
}

function showAiInsights() {
    aiInsightsModal.style.display = 'block';
    aiInsightsContent.innerHTML = `
        <div class="loading">
            <i class="fas fa-spinner fa-spin"></i>
            <p>Analyzing your conversation with AI...</p>
        </div>
    `;
    
    // Fetch AI insights
    fetch(`/ai_insights/${socket.id}`)
        .then(response => response.json())
        .then(data => {
            displayAiInsights(data);
        })
        .catch(error => {
            console.error('Error fetching AI insights:', error);
            aiInsightsContent.innerHTML = `
                <div class="error">
                    <i class="fas fa-exclamation-triangle"></i>
                    <p>Error loading AI insights. Please try again.</p>
                </div>
            `;
        });
}

function hideAiInsightsModal() {
    aiInsightsModal.style.display = 'none';
}

function displayAiInsights(data) {
    if (data.error) {
        aiInsightsContent.innerHTML = `
            <div class="error">
                <i class="fas fa-info-circle"></i>
                <p>${data.error}</p>
            </div>
        `;
        return;
    }
    
    // Handle welcome message for new users
    if (data.welcome_message) {
        aiInsightsContent.innerHTML = `
            <div class="welcome-insights">
                <div class="welcome-icon">
                    <i class="fas fa-heart"></i>
                </div>
                <h3>Welcome to AI Insights!</h3>
                <p>${data.ai_analysis}</p>
                <div class="getting-started">
                    <h4>Getting Started:</h4>
                    <ul>
                        ${data.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                    </ul>
                </div>
                <div class="insight-tip">
                    <i class="fas fa-lightbulb"></i>
                    <span>Start chatting to unlock personalized insights and recommendations!</span>
                </div>
            </div>
        `;
        return;
    }
    
    const { total_interactions, dominant_emotion, emotion_distribution, recent_trend, recommendations, ai_analysis, data_quality } = data;
    
    const trendIcon = recent_trend === 'improving' ? '📈' : 
                     recent_trend === 'declining' ? '📉' : '➡️';
    const trendText = recent_trend === 'improving' ? 'Improving' : 
                     recent_trend === 'declining' ? 'Declining' : 'Stable';
    
    aiInsightsContent.innerHTML = `
        <div class="ai-insights-content">
            <h3>🤖 AI Analysis</h3>
            
            <div class="ai-analysis">
                <h4><i class="fas fa-brain"></i> AI Insights</h4>
                <p>${ai_analysis}</p>
                ${data_quality === 'limited' ? '<div class="data-notice"><i class="fas fa-info-circle"></i> More data needed for deeper insights</div>' : ''}
            </div>
            
            <div class="ai-stats">
                <div class="ai-stat">
                    <div class="ai-stat-number">${total_interactions}</div>
                    <div class="ai-stat-label">Total Interactions</div>
                </div>
                <div class="ai-stat">
                    <div class="ai-stat-number emotion-${dominant_emotion}">${dominant_emotion}</div>
                    <div class="ai-stat-label">Dominant Emotion</div>
                </div>
                <div class="ai-stat">
                    <div class="ai-stat-number">${trendIcon}</div>
                    <div class="ai-stat-label">${trendText} Trend</div>
                </div>
            </div>
            
            <div class="ai-recommendations">
                <h4><i class="fas fa-lightbulb"></i> AI Recommendations</h4>
                ${recommendations.map(rec => `
                    <div class="ai-recommendation">
                        <i class="fas fa-check-circle"></i>
                        ${rec}
                    </div>
                `).join('')}
            </div>
            
            <div class="emotion-breakdown">
                <h4><i class="fas fa-chart-pie"></i> Emotion Distribution</h4>
                <div class="emotion-chart">
                    ${Object.entries(emotion_distribution).map(([emotion, count]) => `
                        <div class="emotion-item ${emotion}">
                            <div class="emotion-count">${count}</div>
                            <div>${emotion.charAt(0).toUpperCase() + emotion.slice(1)}</div>
                        </div>
                    `).join('')}
                </div>
            </div>
            
            ${data.timestamp ? `
                <div class="insight-footer">
                    <small><i class="fas fa-clock"></i> Last updated: ${new Date(data.timestamp).toLocaleString()}</small>
                </div>
            ` : ''}
        </div>
    `;
}

function handleImageUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    // Check file type
    if (!file.type.startsWith('image/')) {
        showNotification('Please select an image file', 'error');
        return;
    }
    
    // Check file size (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
        showNotification('Image file is too large. Please select a file smaller than 10MB', 'error');
        return;
    }
    
    // Upload image
    const formData = new FormData();
    formData.append('image', file);
    formData.append('user_id', socket.id);
    formData.append('username', currentUsername);
    
    fetch('/upload_image', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'emergency') {
            // Handle emergency response
            addBotMessage({
                message: data.message,
                response_type: 'emergency',
                emotion: 'emergency',
                priority: 'critical',
                timestamp: new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})
            });
            showEmergencyAlert();
        } else {
            // Safe image
            showNotification('Image uploaded successfully', 'success');
        }
    })
    .catch(error => {
        console.error('Error uploading image:', error);
        showNotification('Error uploading image', 'error');
    });
    
    // Reset file input
    event.target.value = '';
}

function showEmergencyAlert() {
    // Create emergency alert overlay
    const alertDiv = document.createElement('div');
    alertDiv.className = 'emergency-alert-overlay';
    alertDiv.innerHTML = `
        <div class="emergency-alert">
            <div class="emergency-alert-header">
                <i class="fas fa-exclamation-triangle"></i>
                <h3>EMERGENCY ALERT</h3>
            </div>
            <div class="emergency-alert-body">
                <p>🚨 Emergency resources have been activated</p>
                <p>Please contact emergency services immediately:</p>
                <div class="emergency-numbers">
                    <div class="emergency-number">988 - Suicide Prevention</div>
                    <div class="emergency-number">741741 - Crisis Text Line</div>
                    <div class="emergency-number">911 - Emergency Services</div>
                </div>
            </div>
            <button class="emergency-alert-close" onclick="this.parentElement.parentElement.remove()">
                <i class="fas fa-times"></i>
            </button>
        </div>
    `;
    
    document.body.appendChild(alertDiv);
    
    // Auto-remove after 30 seconds
    setTimeout(() => {
        if (alertDiv.parentElement) {
            alertDiv.remove();
        }
    }, 30000);
}

function displaySentimentSummary(data) {
    const { total_messages, dominant_emotion, emotion_counts, trend, message } = data;
    
    const trendClass = `trend-${trend}`;
    const trendText = trend === 'improving' ? '📈 Improving' : 
                     trend === 'declining' ? '📉 Declining' : '➡️ Stable';
    
    sentimentContent.innerHTML = `
        <div class="sentiment-summary">
            <h3>Your Mental Health Journey</h3>
            <p class="summary-message">${message}</p>
            
            <div class="emotion-chart">
                <div class="emotion-item happy">
                    <div class="emotion-count">${emotion_counts.happy}</div>
                    <div>Happy 😊</div>
                </div>
                <div class="emotion-item neutral">
                    <div class="emotion-count">${emotion_counts.neutral}</div>
                    <div>Neutral 😐</div>
                </div>
                <div class="emotion-item sad">
                    <div class="emotion-count">${emotion_counts.sad}</div>
                    <div>Sad 😢</div>
                </div>
            </div>
            
            <div class="trend-indicator ${trendClass}">
                ${trendText}
            </div>
            
            <div class="summary-stats">
                <p><strong>Total Messages:</strong> ${total_messages}</p>
                <p><strong>Dominant Emotion:</strong> ${dominant_emotion}</p>
            </div>
        </div>
    `;
}

// Socket.IO event handlers
socket.on('connect', function() {
    isConnected = true;
    updateConnectionStatus(true);
    console.log('Connected to server');
});

socket.on('disconnect', function() {
    isConnected = false;
    updateConnectionStatus(false);
    console.log('Disconnected from server');
});

socket.on('status', function(data) {
    addBotMessage({
        message: data.message,
        timestamp: new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})
    });
});

socket.on('user_message', function(data) {
    // User message is already added in sendMessage function
    // This is just for confirmation
});

socket.on('bot_response', function(data) {
    console.log('Bot response received:', data);
    console.log('Response message:', data.message);
    console.log('Response type:', data.response_type);
    addBotMessage(data);
    
    // Add emotion indicator if available
    if (data.emotion) {
        const lastMessage = messagesContainer.lastElementChild;
        const messageText = lastMessage.querySelector('.message-text');
        const emotionSpan = document.createElement('span');
        emotionSpan.className = `emotion-indicator emotion-${data.emotion}`;
        emotionSpan.textContent = `Detected: ${data.emotion}`;
        messageText.appendChild(emotionSpan);
    }
    
    // Add AI indicator if it's an AI response
    if (data.response_type === 'ai_agent' || data.ai_model === 'gpt-3.5-turbo' || data.ai_model === 'gpt-4') {
        const lastMessage = messagesContainer.lastElementChild;
        const messageText = lastMessage.querySelector('.message-text');
        const aiSpan = document.createElement('span');
        aiSpan.className = 'emotion-indicator emotion-ai';
        aiSpan.textContent = '🤖 AI Powered';
        messageText.appendChild(aiSpan);
    }
});

socket.on('sentiment_summary', function(data) {
    displaySentimentSummary(data);
});

function updateConnectionStatus(connected) {
    const statusDot = statusIndicator.querySelector('.status-dot');
    const statusText = statusIndicator.querySelector('span:last-child');
    
    if (connected) {
        statusDot.style.background = '#4CAF50';
        statusText.textContent = 'Connected';
    } else {
        statusDot.style.background = '#f44336';
        statusText.textContent = 'Disconnected';
    }
}

// Utility functions
function showNotification(message, type = 'info') {
    // Simple notification system
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'error' ? '#f44336' : '#4CAF50'};
        color: white;
        padding: 15px 20px;
        border-radius: 10px;
        z-index: 1001;
        animation: slideInRight 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Add CSS animations for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(100%);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes slideOutRight {
        from {
            opacity: 1;
            transform: translateX(0);
        }
        to {
            opacity: 0;
            transform: translateX(100%);
        }
    }
`;
document.head.appendChild(style);

// Enhanced Features - New Functionality

// New DOM Elements for Enhanced Features
const settingsBtn = document.getElementById('settings-btn');
const settingsPanel = document.getElementById('settings-panel');
const closeSettings = document.getElementById('close-settings');
const moodTrackerBtn = document.getElementById('mood-tracker-btn');
const moodTrackerPanel = document.getElementById('mood-tracker-panel');
const closeMoodTracker = document.getElementById('close-mood-tracker');
const resourcesBtn = document.getElementById('resources-btn');
const resourcesPanel = document.getElementById('resources-panel');
const closeResources = document.getElementById('close-resources');

// Settings elements
const darkModeToggle = document.getElementById('dark-mode');
const soundEffectsToggle = document.getElementById('sound-effects');
const responseSpeedSlider = document.getElementById('response-speed');
const speedValue = document.getElementById('speed-value');
const aiStyleSelect = document.getElementById('ai-style');

// Mood tracker elements
const moodChart = document.getElementById('moodChart');
const todayMood = document.getElementById('today-mood');
const weeklyAverage = document.getElementById('weekly-average');
const emergencyCount = document.getElementById('emergency-count');

// Global variables for enhanced features
let moodHistory = JSON.parse(localStorage.getItem('moodHistory') || '[]');
let emergencyCountValue = parseInt(localStorage.getItem('emergencyCount') || '0');
let chart = null;

// Initialize enhanced features
document.addEventListener('DOMContentLoaded', function() {
    initializeEnhancedFeatures();
    loadSettings();
    updateMoodTracker();
    initializeMoodChart();
});

// Initialize all enhanced features
function initializeEnhancedFeatures() {
    // Panel toggles
    if (settingsBtn) settingsBtn.addEventListener('click', () => togglePanel('settings'));
    if (closeSettings) closeSettings.addEventListener('click', () => togglePanel('settings'));
    if (moodTrackerBtn) moodTrackerBtn.addEventListener('click', () => togglePanel('mood-tracker'));
    if (closeMoodTracker) closeMoodTracker.addEventListener('click', () => togglePanel('mood-tracker'));
    if (resourcesBtn) resourcesBtn.addEventListener('click', () => togglePanel('resources'));
    if (closeResources) closeResources.addEventListener('click', () => togglePanel('resources'));

    // Settings event listeners
    if (darkModeToggle) darkModeToggle.addEventListener('change', toggleDarkMode);
    if (soundEffectsToggle) soundEffectsToggle.addEventListener('change', toggleSoundEffects);
    if (responseSpeedSlider) {
        responseSpeedSlider.addEventListener('input', updateResponseSpeed);
        updateResponseSpeed(); // Initialize display
    }
    if (aiStyleSelect) aiStyleSelect.addEventListener('change', updateAIStyle);

    // Close panels when clicking outside
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.settings-panel') && !e.target.closest('#settings-btn')) {
            settingsPanel?.classList.remove('active');
        }
        if (!e.target.closest('.mood-tracker-panel') && !e.target.closest('#mood-tracker-btn')) {
            moodTrackerPanel?.classList.remove('active');
        }
        if (!e.target.closest('.resources-panel') && !e.target.closest('#resources-btn')) {
            resourcesPanel?.classList.remove('active');
        }
    });
}

// Panel toggle function
function togglePanel(panelName) {
    const panel = document.getElementById(`${panelName}-panel`);
    if (panel) {
        panel.classList.toggle('active');
    }
}

// Settings functions
function loadSettings() {
    const settings = JSON.parse(localStorage.getItem('appSettings') || '{}');
    
    if (darkModeToggle) darkModeToggle.checked = settings.darkMode || false;
    if (soundEffectsToggle) soundEffectsToggle.checked = settings.soundEffects !== false;
    if (responseSpeedSlider) responseSpeedSlider.value = settings.responseSpeed || 3;
    if (aiStyleSelect) aiStyleSelect.value = settings.aiStyle || 'friendly';
    
    // Apply dark mode if enabled
    if (settings.darkMode) {
        document.body.classList.add('dark-mode');
    }
}

function saveSettings() {
    const settings = {
        darkMode: darkModeToggle?.checked || false,
        soundEffects: soundEffectsToggle?.checked !== false,
        responseSpeed: parseInt(responseSpeedSlider?.value) || 3,
        aiStyle: aiStyleSelect?.value || 'friendly'
    };
    localStorage.setItem('appSettings', JSON.stringify(settings));
}

function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    saveSettings();
}

function toggleSoundEffects() {
    saveSettings();
}

function updateResponseSpeed() {
    if (speedValue) {
        speedValue.textContent = responseSpeedSlider.value;
    }
    saveSettings();
}

function updateAIStyle() {
    saveSettings();
}

// Mood tracking functions
function trackMood(emotion, confidence) {
    const moodData = {
        date: new Date().toISOString(),
        emotion: emotion,
        confidence: confidence,
        timestamp: Date.now()
    };
    
    moodHistory.push(moodData);
    
    // Keep only last 30 days
    const thirtyDaysAgo = Date.now() - (30 * 24 * 60 * 60 * 1000);
    moodHistory = moodHistory.filter(mood => mood.timestamp > thirtyDaysAgo);
    
    localStorage.setItem('moodHistory', JSON.stringify(moodHistory));
    updateMoodTracker();
    updateMoodChart();
}

function updateMoodTracker() {
    if (!moodHistory.length) return;
    
    // Today's mood
    const today = new Date().toDateString();
    const todayMoods = moodHistory.filter(mood => 
        new Date(mood.timestamp).toDateString() === today
    );
    
    if (todayMoods.length > 0) {
        const latestMood = todayMoods[todayMoods.length - 1];
        if (todayMood) {
            todayMood.textContent = latestMood.emotion.charAt(0).toUpperCase() + latestMood.emotion.slice(1);
        }
    }
    
    // Weekly average
    const weekAgo = Date.now() - (7 * 24 * 60 * 60 * 1000);
    const weeklyMoods = moodHistory.filter(mood => mood.timestamp > weekAgo);
    
    if (weeklyMoods.length > 0) {
        const emotionCounts = weeklyMoods.reduce((acc, mood) => {
            acc[mood.emotion] = (acc[mood.emotion] || 0) + 1;
            return acc;
        }, {});
        
        const dominantEmotion = Object.keys(emotionCounts).reduce((a, b) => 
            emotionCounts[a] > emotionCounts[b] ? a : b
        );
        
        if (weeklyAverage) {
            weeklyAverage.textContent = dominantEmotion.charAt(0).toUpperCase() + dominantEmotion.slice(1);
        }
    }
    
    // Emergency count
    if (emergencyCount) {
        emergencyCount.textContent = emergencyCountValue;
    }
}

function initializeMoodChart() {
    if (!moodChart) return;
    
    const ctx = moodChart.getContext('2d');
    
    // Prepare data for last 7 days
    const last7Days = [];
    for (let i = 6; i >= 0; i--) {
        const date = new Date();
        date.setDate(date.getDate() - i);
        last7Days.push(date.toISOString().split('T')[0]);
    }
    
    const chartData = last7Days.map(date => {
        const dayMoods = moodHistory.filter(mood => 
            mood.date.startsWith(date)
        );
        
        if (dayMoods.length === 0) return 0;
        
        // Convert emotions to numeric values for charting
        const emotionValues = {
            'sad': -1,
            'neutral': 0,
            'happy': 1
        };
        
        const avgValue = dayMoods.reduce((sum, mood) => 
            sum + (emotionValues[mood.emotion] || 0), 0
        ) / dayMoods.length;
        
        return avgValue;
    });
    
    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: last7Days.map(date => new Date(date).toLocaleDateString('en-US', { weekday: 'short' })),
            datasets: [{
                label: 'Mood Trend',
                data: chartData,
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                tension: 0.4,
                fill: true
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    min: -1,
                    max: 1,
                    ticks: {
                        callback: function(value) {
                            if (value === -1) return 'Sad';
                            if (value === 0) return 'Neutral';
                            if (value === 1) return 'Happy';
                            return '';
                        }
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                }
            }
        }
    });
}

function updateMoodChart() {
    if (!chart) return;
    
    // Update chart with new data
    const last7Days = [];
    for (let i = 6; i >= 0; i--) {
        const date = new Date();
        date.setDate(date.getDate() - i);
        last7Days.push(date.toISOString().split('T')[0]);
    }
    
    const chartData = last7Days.map(date => {
        const dayMoods = moodHistory.filter(mood => 
            mood.date.startsWith(date)
        );
        
        if (dayMoods.length === 0) return 0;
        
        const emotionValues = {
            'sad': -1,
            'neutral': 0,
            'happy': 1
        };
        
        const avgValue = dayMoods.reduce((sum, mood) => 
            sum + (emotionValues[mood.emotion] || 0), 0
        ) / dayMoods.length;
        
        return avgValue;
    });
    
    chart.data.labels = last7Days.map(date => new Date(date).toLocaleDateString('en-US', { weekday: 'short' }));
    chart.data.datasets[0].data = chartData;
    chart.update();
}

// Quick response functions
function sendQuickResponse(message) {
    console.log('Quick response clicked:', message);
    
    // Check if chat interface is active
    const chatInterface = document.getElementById('chat-interface');
    if (!chatInterface || chatInterface.style.display === 'none') {
        console.log('Chat interface not active, starting chat first...');
        // Start chat first
        startChat();
        // Wait a bit for the interface to initialize
        setTimeout(() => {
            sendQuickResponse(message);
        }, 500);
        return;
    }
    
    if (!messageInput) {
        console.error('Message input element not found');
        alert('Error: Message input not found. Please refresh the page.');
        return;
    }
    
    if (!socket || !socket.connected) {
        console.error('Socket not connected');
        alert('Error: Not connected to chat. Please refresh the page.');
        return;
    }
    
    try {
        messageInput.value = message;
        console.log('Message set to input:', message);
        
        // Call sendMessage directly
        sendMessage();
        console.log('Message sent successfully');
    } catch (error) {
        console.error('Error in sendQuickResponse:', error);
        alert('Error sending quick response. Please try typing manually.');
    }
}

// Self-help tool functions
function startBreathingExercise() {
    alert('🫁 Breathing Exercise\n\n1. Breathe in slowly for 4 counts\n2. Hold your breath for 4 counts\n3. Breathe out slowly for 4 counts\n4. Repeat 5 times\n\nThis will help calm your nervous system.');
}

function startMeditation() {
    alert('🧘 Guided Meditation\n\n1. Find a quiet, comfortable space\n2. Close your eyes and focus on your breathing\n3. Notice your thoughts without judgment\n4. Gently return focus to your breath\n5. Continue for 5-10 minutes\n\nThis practice can help reduce stress and anxiety.');
}

function showCopingStrategies() {
    alert('💡 Coping Strategies\n\n• Deep breathing exercises\n• Progressive muscle relaxation\n• Mindfulness meditation\n• Physical exercise\n• Talking to a trusted friend\n• Engaging in hobbies\n• Journaling your thoughts\n• Seeking professional help when needed');
}

// Enhanced message handling with mood tracking
function addBotMessage(data) {
    console.log('addBotMessage called with:', data);
    
    // Handle both data object and individual parameters for backward compatibility
    let message, emotion, confidence, responseType, aiModel;
    
    if (typeof data === 'object' && data.message) {
        // Data object format
        message = data.message;
        emotion = data.emotion;
        confidence = data.confidence;
        responseType = data.response_type;
        aiModel = data.ai_model;
        console.log('Parsed data object - message:', message, 'type:', responseType);
    } else {
        // Individual parameters format (for backward compatibility)
        message = data;
        emotion = arguments[1];
        confidence = arguments[2];
        responseType = arguments[3];
        aiModel = arguments[4];
        console.log('Parsed individual params - message:', message, 'type:', responseType);
    }
    
    // Track mood
    if (emotion && confidence !== undefined) {
        trackMood(emotion, confidence);
    }
    
    // Create message element
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.innerHTML = '<i class="fas fa-robot"></i>';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';
    
    // Add emergency styling for emergency messages
    if (responseType === 'emergency') {
        messageDiv.classList.add('emergency-message');
        textDiv.innerHTML = `<div class="emergency-response">${message}</div>`;
    } else {
        textDiv.textContent = message;
    }
    
    // Add AI indicator if it's an AI response
    if (responseType === 'ai_agent' || aiModel === 'gpt-3.5-turbo' || aiModel === 'gpt-4') {
        const aiIndicator = document.createElement('span');
        aiIndicator.className = 'ai-indicator';
        aiIndicator.innerHTML = ' <i class="fas fa-brain"></i> AI';
        textDiv.appendChild(aiIndicator);
    }
    
    contentDiv.appendChild(textDiv);
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);
    
    console.log('Adding message to DOM:', message);
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    console.log('Message added to DOM successfully');
    
    // Play sound effect
    playSound('message');
}

// Enhanced emergency handling
const originalShowEmergencyAlert = showEmergencyAlert;
function showEmergencyAlert(message) {
    emergencyCountValue++;
    localStorage.setItem('emergencyCount', emergencyCountValue.toString());
    updateMoodTracker();
    
    // Call original function
    originalShowEmergencyAlert(message);
}

// Sound effects
function playSound(soundType) {
    if (!soundEffectsToggle?.checked) return;
    
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    switch(soundType) {
        case 'message':
            oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
            break;
        case 'emergency':
            oscillator.frequency.setValueAtTime(1200, audioContext.currentTime);
            break;
        case 'success':
            oscillator.frequency.setValueAtTime(600, audioContext.currentTime);
            break;
    }
    
    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.5);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.5);
}

// Enhanced sendMessage with sound effects
function sendMessage() {
    const message = messageInput.value.trim();
    console.log('sendMessage called:', message, 'isConnected:', isConnected);
    
    if (!message || !isConnected) {
        console.log('Message not sent - empty message or not connected');
        return;
    }
    
    // Play sound effect
    playSound('message');
    
    // Add user message to chat
    addMessage(message, 'user', currentUsername);
    
    // Send to server
    console.log('Sending message to server:', message);
    socket.emit('message', { message: message });
    
    // Clear input
    messageInput.value = '';
    messageInput.style.height = 'auto';
    sendBtn.disabled = true;
}

// Enhanced addUserMessage with sound effects
function addUserMessage(message, username) {
    playSound('message');
    addMessage(message, 'user', username);
}

// Enhanced showEmergencyAlert with sound effects
function showEmergencyAlert(message) {
    playSound('emergency');
    
    // Show emergency modal
    const emergencyModal = document.getElementById('emergency-alert-modal');
    const emergencyMessage = document.getElementById('emergency-message');
    
    if (emergencyModal && emergencyMessage) {
        emergencyMessage.textContent = message;
        emergencyModal.style.display = 'block';
    } else {
        alert('🚨 EMERGENCY ALERT: ' + message);
    }
}
