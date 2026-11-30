# KDU Chatbot - Professional Styling Guide

## Overview
The Kyungdong University Chatbot now features a **professional, modern, and responsive** UI with:
- Gradient backgrounds and smooth animations
- Professional color scheme (Blue & Purple)
- Enhanced typography and spacing
- Mobile-responsive design
- Professional component styling

---

## Color Scheme

### Primary Colors
- **Blue Gradient**: `#1f4788` → `#2d5ba3` (Primary brand color)
- **Purple Gradient**: `#667eea` → `#764ba2` (Interactive elements)
- **Green**: `#4CAF50` (Success/Sources)
- **Background**: Gradient `#f5f7fa` → `#c3cfe2`

### Text Colors
- **Primary Text**: `#1f4788`
- **Secondary Text**: `#555555`
- **White**: `#FFFFFF`
- **Light Gray**: `#f5f5f5`

---

## Component Styling

### 1. Header Container
```css
.header-container {
    background: linear-gradient(135deg, #1f4788 0%, #2d5ba3 100%);
    color: white;
    padding: 3rem 2rem;
    border-radius: 15px;
    box-shadow: 0 8px 32px rgba(31, 71, 136, 0.2);
}
```
**Features:**
- Gradient blue background
- Large shadow for depth
- Rounded corners
- Professional padding

### 2. Chat Messages

#### User Message
```css
.chat-message-user {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 1.2rem;
    border-radius: 15px;
    border-left: 4px solid #667eea;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
}
```

#### Assistant Message
```css
.chat-message-assistant {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    color: #1f4788;
    padding: 1.2rem;
    border-radius: 15px;
    border-left: 4px solid #1f4788;
    box-shadow: 0 4px 15px rgba(31, 71, 136, 0.1);
}
```

### 3. Source Badge
```css
.source-badge {
    background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
    color: white;
    padding: 0.5rem 1rem;
    border-radius: 25px;
    font-weight: 600;
    box-shadow: 0 4px 15px rgba(76, 175, 80, 0.2);
}
```

### 4. Buttons
```css
.stButton > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border-radius: 10px;
    padding: 0.8rem 1.5rem;
    font-weight: 600;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4);
}
```

### 5. Input Fields
```css
.stChatInputContainer input {
    border: 2px solid #e0e0e0;
    border-radius: 10px;
    padding: 0.8rem 1rem;
    font-size: 1em;
    transition: all 0.3s ease;
}

.stChatInputContainer input:focus {
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}
```

---

## Animations

### Slide In (Right)
```css
@keyframes slideInRight {
    from {
        opacity: 0;
        transform: translateX(20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}
```

### Slide In (Left)
```css
@keyframes slideInLeft {
    from {
        opacity: 0;
        transform: translateX(-20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}
```

---

## Typography

### Font Family
- **Primary**: `'Segoe UI', Tahoma, Geneva, Verdana, sans-serif`

### Font Sizes
- **Heading 1 (Header)**: `2.8em`, Weight: `700`
- **Heading 2 (Sections)**: `1.3em`, Weight: `700`
- **Body Text**: `1em`, Weight: `400`
- **Small Text**: `0.95em`

---

## Spacing & Layout

### Padding Standards
- **Large**: `3rem 2rem` (Header)
- **Medium**: `1.5rem` (Sections)
- **Small**: `1rem` (Cards)
- **Tiny**: `0.5rem` (Elements)

### Margins
- **Vertical Gap**: `1rem - 2rem`
- **Between Messages**: `0.8rem`
- **Bottom Spacing**: `1.5rem - 2rem`

---

## Responsive Design

### Mobile (max-width: 768px)
```css
@media (max-width: 768px) {
    .header-container h1 {
        font-size: 2em;
    }
    
    [data-testid="stMainBlockContainer"] {
        padding: 1rem;
        margin: 0.5rem;
    }
    
    .chat-message-user, .chat-message-assistant {
        padding: 1rem;
        margin: 0.5rem 0;
    }
}
```

---

## Sidebar Styling

### Sidebar Header
```css
.sidebar-header {
    color: white;
    font-size: 1.3em;
    font-weight: 700;
    margin-bottom: 1rem;
    padding: 1rem 0;
    border-bottom: 2px solid rgba(255, 255, 255, 0.2);
}
```

### Info Boxes
```css
.info-box {
    background: rgba(255, 255, 255, 0.1);
    padding: 1rem;
    border-radius: 10px;
    color: white;
    margin-bottom: 1.5rem;
}
```

---

## Status & Alert Messages

### Success Box
```css
.success-box {
    background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
    color: white;
    padding: 1rem;
    border-radius: 10px;
}
```

### Info Box (Alternative)
```css
.info-box {
    background: linear-gradient(135deg, #2196F3 0%, #1976D2 100%);
    color: white;
    padding: 1rem;
    border-radius: 10px;
}
```

---

## Shadow Layers

### Layer 1 (Subtle)
```css
box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
```

### Layer 2 (Medium)
```css
box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
```

### Layer 3 (Deep)
```css
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
```

---

## Hover Effects

### Button Hover
- Translate up: `2px`
- Shadow increase: `0.5em`
- Color inversion effect

### Link Hover
- Underline appearance
- Color change to `#667eea`

---

## Implementation Notes

1. **Gradient Consistency**: All major elements use blue-purple gradients
2. **Border Radius**: 10-15px for consistency
3. **Spacing**: Built on 0.5rem units for consistency
4. **Shadows**: Three-layer system for depth perception
5. **Animations**: 0.3s ease timing for smoothness
6. **Mobile First**: Design scales down gracefully

---

## Usage in Streamlit

All styling is applied via `st.markdown(..., unsafe_allow_html=True)`:

```python
st.markdown("""
<div class="header-container">
    <h1>Your Content</h1>
</div>
""", unsafe_allow_html=True)
```

---

## Browser Compatibility

✅ Chrome 90+
✅ Firefox 88+
✅ Safari 14+
✅ Edge 90+

---

## Customization

To modify colors globally, update the CSS variables in the `load_custom_css()` function in `app.py`.

Example:
```python
# Change primary blue
# From: #1f4788
# To: #003a7a
```

---

## Future Enhancements

- [ ] Dark mode toggle
- [ ] Custom theme selector
- [ ] Accessibility improvements (WCAG AA)
- [ ] Additional animation library
- [ ] Font size customization
- [ ] Contrast mode options

---

**Last Updated**: 2026-11-30
**Version**: 1.0 (Professional CSS)
