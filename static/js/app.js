/**
 * Format response text with proper line breaks and bullet points
 */
function formatResponseText(text) {
    // Split by double newlines for paragraphs/sections
    const sections = text.split('\n\n');
    
    return sections.map(section => {
        // Check if this section is a list (contains bullet points)
        if (section.includes('\n') && section.split('\n').some(line => line.trim().startsWith('•'))) {
            // Create a list element
            const lines = section.split('\n').filter(line => line.trim());
            return lines.map(line => {
                // If it starts with bullet, keep it; otherwise add one
                const cleanLine = line.trim().startsWith('•') ? line.trim() : '• ' + line.trim();
                return cleanLine;
            }).join('\n');
        }
        // Otherwise return as-is (paragraph)
        return section.trim();
    }).filter(s => s).join('\n\n');
}

/**
 * Convert formatted text to HTML with proper line breaks and bullet styling
 */
function textToHTML(text) {
    const sections = text.split('\n\n');
    
    return sections.map(section => {
        const lines = section.split('\n');
        
        // Check if this is a bullet list
        const isList = lines.some(line => line.trim().startsWith('•'));
        
        if (isList) {
            const listItems = lines
                .filter(line => line.trim())
                .map(line => {
                    const content = line.trim().startsWith('•') 
                        ? line.trim().substring(1).trim() 
                        : line.trim();
                    return `<li>${escapeHtml(content)}</li>`;
                });
            return `<ul style="margin: 10px 0; padding-left: 20px;">${listItems.join('')}</ul>`;
        } else {
            // Regular paragraph
            const text = lines.join(' ').trim();
            return text ? `<p style="margin: 8px 0; line-height: 1.6;">${escapeHtml(text)}</p>` : '';
        }
    }).filter(s => s).join('');
}

/**
 * Escape HTML special characters
 */
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const chatForm = document.getElementById('chatForm');
const sendBtn = document.getElementById('sendBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const suggestions = document.getElementById('suggestions');

// State
let isLoading = false;
let conversationHistory = [];

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    chatForm.addEventListener('submit', handleSubmit);
    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSubmit(e);
        }
    });
});

/**
 * Handle form submission
 */
async function handleSubmit(event) {
    event.preventDefault();
    
    const message = messageInput.value.trim();
    if (!message || isLoading) return;
    
    // Clear input
    messageInput.value = '';
    messageInput.focus();
    
    // Send message
    await sendMessage(message);
}

/**
 * Send message to chatbot
 */
async function sendMessage(message) {
    if (isLoading) return;
    
    // Add user message to chat
    addMessage('user', message);
    conversationHistory.push({ role: 'user', content: message });
    
    // Hide suggestions on first message
    if (conversationHistory.length === 1) {
        suggestions.style.display = 'none';
    }
    
    // Show loading indicator
    setLoading(true);
    
    try {
        // Send request to backend
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                history: conversationHistory.slice(0, -1)
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            // Add assistant response
            addMessage('assistant', data.response, data.sources);
            conversationHistory.push({ 
                role: 'assistant', 
                content: data.response,
                sources: data.sources 
            });
        } else {
            addMessage('assistant', '❌ Sorry, I encountered an error processing your request. Please try again.');
        }
    } catch (error) {
        console.error('Error:', error);
        addMessage('assistant', '❌ Unable to connect to the assistant. Please check your connection and try again.');
    } finally {
        setLoading(false);
    }
}

/**
 * Add message to chat display
 */
function addMessage(role, content, sources = null) {
    // Remove welcome message on first real message
    const welcomeMsg = chatMessages.querySelector('.welcome-message');
    if (welcomeMsg && role === 'assistant') {
        welcomeMsg.remove();
    }
    
    // Create message element
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    // Message content
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Format content based on role
    if (role === 'assistant') {
        // Use HTML formatting for assistant responses with bullet points
        contentDiv.innerHTML = textToHTML(content);
    } else {
        // Plain text for user messages
        contentDiv.textContent = content;
    }
    
    // Add avatar
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.textContent = role === 'user' ? '👤' : '🤖';
    
    // Append in correct order
    if (role === 'user') {
        messageDiv.appendChild(contentDiv);
        messageDiv.appendChild(avatarDiv);
    } else {
        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(contentDiv);
    }
    
    chatMessages.appendChild(messageDiv);
    
    // Add sources if present
    if (sources && sources.length > 0 && role === 'assistant') {
        const sourcesDiv = document.createElement('div');
        sourcesDiv.className = 'sources-container';
        
        const titleDiv = document.createElement('div');
        titleDiv.className = 'sources-title';
        titleDiv.innerHTML = `📚 Retrieved Sources (${sources.length} document${sources.length !== 1 ? 's' : ''})`;
        sourcesDiv.appendChild(titleDiv);
        
        // Add each source
        sources.forEach((source, index) => {
            const sourceItemDiv = document.createElement('div');
            sourceItemDiv.className = 'source-item';
            
            // Source content
            const contentP = document.createElement('p');
            contentP.className = 'source-content';
            contentP.textContent = source.content;
            
            // Source metadata
            const metaDiv = document.createElement('div');
            metaDiv.className = 'source-meta';
            
            const categorySpan = document.createElement('span');
            categorySpan.textContent = `📂 ${source.category}`;
            
            const relevanceSpan = document.createElement('span');
            relevanceSpan.className = 'relevance-badge';
            relevanceSpan.textContent = `Relevance: ${(source.relevance_score * 100).toFixed(0)}%`;
            
            metaDiv.appendChild(categorySpan);
            metaDiv.appendChild(relevanceSpan);
            
            sourceItemDiv.appendChild(contentP);
            sourceItemDiv.appendChild(metaDiv);
            
            sourcesDiv.appendChild(sourceItemDiv);
        });
        
        chatMessages.appendChild(sourcesDiv);
    }
    
    // Scroll to bottom
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 0);
}

/**
 * Set loading state
 */
function setLoading(loading) {
    isLoading = loading;
    
    if (loading) {
        loadingIndicator.classList.add('active');
        sendBtn.disabled = true;
        messageInput.disabled = true;
    } else {
        loadingIndicator.classList.remove('active');
        sendBtn.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

/**
 * Export functions for inline onclick handlers
 */
window.sendMessage = sendMessage;
