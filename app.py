import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import calendar
import time
from streamlit_option_menu import option_menu

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the HTML design exactly
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@300;400;600;700&display=swap');
    
    /* Reset and base styles */
    .main .block-container {
        padding: 0;
        max-width: 100%;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Sidebar styling */
    .css-1d391kg {
        background: white;
        padding: 25px 20px;
        box-shadow: 0 0 25px rgba(0,0,0,0.1);
    }
    
    /* Logo section */
    .logo-section {
        display: flex;
        align-items: center;
        gap: 15px;
        margin-bottom: 40px;
        padding: 0 10px;
    }
    
    .logo {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 18px;
    }
    
    .app-title {
        font-size: 24px;
        font-weight: 700;
        color: #333;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Streak card */
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .streak-label {
        font-size: 14px;
        opacity: 0.9;
        margin-bottom: 5px;
    }
    
    .streak-count {
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .streak-fire {
        font-size: 24px;
    }
    
    /* Navigation styling */
    .nav-section {
        flex: 1;
    }
    
    .nav-title {
        font-size: 12px;
        color: #6c757d;
        text-transform: uppercase;
        font-weight: 600;
        margin-bottom: 15px;
        padding: 0 10px;
    }
    
    /* Main content area */
    .main-content {
        padding: 25px;
        background: transparent;
    }
    
    /* Header styling */
    .header {
        background: white;
        padding: 15px 30px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 25px;
    }
    
    .page-title {
        font-size: 28px;
        font-weight: 700;
        color: #333;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .user-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 15px;
        background: #f8f9fa;
        border-radius: 25px;
    }
    
    .user-avatar {
        width: 35px;
        height: 35px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 14px;
    }
    
    .user-name {
        font-weight: 600;
        color: #333;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Card styling */
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 25px;
    }
    
    .card-title {
        font-size: 20px;
        font-weight: 600;
        color: #333;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #f8f9fa;
        display: flex;
        align-items: center;
        gap: 10px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Dashboard grid */
    .dashboard-grid {
        display: grid;
        grid-template-columns: 2fr 1fr;
        gap: 25px;
    }
    
    .left-column, .right-column {
        display: flex;
        flex-direction: column;
        gap: 25px;
    }
    
    /* Deadline items */
    .deadline-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .deadline-item:last-child {
        border-bottom: none;
    }
    
    .deadline-info {
        display: flex;
        flex-direction: column;
        gap: 5px;
    }
    
    .deadline-subject {
        font-weight: 600;
        color: #333;
        font-family: 'Segoe UI', sans-serif;
    }
    
    .deadline-date {
        font-size: 14px;
        color: #6c757d;
    }
    
    .deadline-badge {
        background: #ff6b6b;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Study history table */
    .study-table {
        width: 100%;
        border-collapse: collapse;
    }
    
    .study-table th, .study-table td {
        padding: 12px 15px;
        text-align: left;
        border-bottom: 1px solid #e9ecef;
    }
    
    .study-table th {
        background: #f8f9fa;
        font-weight: 600;
        color: #495057;
    }
    
    .study-table tr:hover {
        background: #f8f9fa;
    }
    
    .hours-badge {
        background: #667eea;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Weekly study hours */
    .week-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 10px;
        margin-top: 15px;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 15px 10px;
        border-radius: 10px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .day-cell:hover {
        background: #667eea;
        color: white;
    }
    
    .day-label {
        font-size: 12px;
        color: #6c757d;
        margin-bottom: 5px;
    }
    
    .hours {
        font-size: 16px;
        font-weight: 600;
        color: #333;
    }
    
    /* Calendar styling */
    .calendar-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
    }
    
    .calendar-month {
        font-weight: 600;
        color: #333;
        font-size: 18px;
    }
    
    .calendar-nav {
        display: flex;
        gap: 10px;
    }
    
    .calendar-nav button {
        background: #f8f9fa;
        border: none;
        padding: 8px 12px;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: bold;
    }
    
    .calendar-nav button:hover {
        background: #667eea;
        color: white;
    }
    
    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .calendar-day {
        padding: 15px 5px;
        text-align: center;
        border-radius: 8px;
        font-size: 14px;
        transition: all 0.3s ease;
        min-height: 60px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .calendar-day.header {
        font-weight: 600;
        background: #f8f9fa;
        font-size: 12px;
        color: #6c757d;
        min-height: auto;
        padding: 10px 5px;
    }
    
    .calendar-day.today {
        background: #667eea;
        color: white;
        font-weight: bold;
    }
    
    .calendar-day.other-month {
        color: #ccc;
    }
    
    .calendar-day:not(.header):not(.other-month):hover {
        background: #e9ecef;
        cursor: pointer;
    }
    
    /* Today's schedule */
    .today-schedule {
        margin-top: 20px;
    }
    
    .schedule-item {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 12px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .schedule-item:last-child {
        border-bottom: none;
    }
    
    .schedule-time {
        font-weight: 600;
        color: #333;
        min-width: 80px;
        font-size: 14px;
    }
    
    .schedule-task {
        color: #495057;
        font-size: 14px;
    }
    
    /* Timer styling */
    .timer-container {
        text-align: center;
        padding: 40px 0;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: 700;
        color: #333;
        margin: 30px 0;
        font-family: 'Courier New', monospace;
    }
    
    .timer-motto {
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 30px;
        font-style: italic;
    }
    
    .timer-controls {
        display: flex;
        gap: 15px;
        justify-content: center;
    }
    
    .timer-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 16px;
        min-width: 120px;
    }
    
    .timer-btn.start {
        background: #51cf66;
        color: white;
    }
    
    .timer-btn.pause {
        background: #ffd43b;
        color: white;
    }
    
    .timer-btn.reset {
        background: #ff6b6b;
        color: white;
    }
    
    .timer-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    }
    
    /* Motivation zone */
    .motivation-content {
        text-align: center;
    }
    
    .daily-quote {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
    }
    
    .quote-text {
        font-size: 20px;
        font-style: italic;
        color: #495057;
        line-height: 1.6;
        margin-bottom: 15px;
    }
    
    .streak-motivation {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
    }
    
    .streak-motivation-text {
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
        margin-top: 20px;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 10px;
    }
    
    .stat-label {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Dashboard'
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'current_date' not in st.session_state:
    st.session_state.current_date = datetime.now()

# Sidebar
with st.sidebar:
    # Logo section
    st.markdown("""
    <div class="logo-section">
        <div class="logo">TT</div>
        <h1 class="app-title">Task Tackler</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak card
    st.markdown("""
    <div class="streak-card">
        <div class="streak-label">Current Streak</div>
        <div class="streak-count">3 Days</div>
        <div class="streak-fire">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation menu
    st.markdown('<div class="nav-title">MAIN MENU</div>', unsafe_allow_html=True)
    
    selected = option_menu(
        menu_title=None,
        options=["Dashboard", "AI Smart Calendar", "Focus Timer", "Motivation Zone"],
        icons=["📊", "📅", "⏱️", "💪"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#667eea", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "padding": "15px 20px",
                "border-radius": "12px",
                "font-weight": "600",
                "color": "#333",
                "text-decoration": "none",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                "color": "white",
                "box-shadow": "0 5px 15px rgba(102, 126, 234, 0.4)",
            },
        }
    )
    
    st.session_state.current_page = selected

# Main content area
st.markdown(f"""
<div class="main-content">
    <header class="header">
        <h1 class="page-title">{st.session_state.current_page}</h1>
        <div class="user-profile">
            <div class="user-avatar">JS</div>
            <span class="user-name">Jastine Mae Siega</span>
        </div>
    </header>
</div>
""", unsafe_allow_html=True)

# Page content based on selection
if st.session_state.current_page == "Dashboard":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 Upcoming Deadlines</h2>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">System Fundamentals</div>
                    <div class="deadline-date">Due: Oct 5, 2025</div>
                </div>
                <span class="deadline-badge">Tomorrow</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Application Devt.</div>
                    <div class="deadline-date">Due: Oct 6, 2025</div>
                </div>
                <span class="deadline-badge">2 days</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Rizal</div>
                    <div class="deadline-date">Due: Oct 4, 2025</div>
                </div>
                <span class="deadline-badge">Today</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Study History
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📚 Study History</h2>
            <table class="study-table">
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Subject</th>
                        <th>Hours</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Sept 29</td>
                        <td>System Fundamentals</td>
                        <td><span class="hours-badge">4h</span></td>
                    </tr>
                    <tr>
                        <td>Oct 2</td>
                        <td>Application Devt.</td>
                        <td><span class="hours-badge">7h</span></td>
                    </tr>
                    <tr>
                        <td>Oct 1</td>
                        <td>Rizal</td>
                        <td><span class="hours-badge">2h</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📊 Weekly Study Hours</h2>
            <div class="week-grid">
                <div class="day-cell">
                    <div class="day-label">Mon</div>
                    <div class="hours">4h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Tue</div>
                    <div class="hours">5h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Wed</div>
                    <div class="hours">6h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Thu</div>
                    <div class="hours">7h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Fri</div>
                    <div class="hours">8h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sat</div>
                    <div class="hours">9h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sun</div>
                    <div class="hours">10h</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # AI Smart Calendar (Dashboard version)
        st.markdown("""
        <div class="card">
            <h2 class="card-title">🤖 AI Smart Calendar</h2>
            <div class="calendar-header">
                <div class="calendar-month">October 2025</div>
                <div class="calendar-nav">
                    <button onclick="changeMonth(-1)">‹</button>
                    <button onclick="changeMonth(1)">›</button>
                </div>
            </div>
            <div class="calendar-grid" id="dashboardCalendar">
                <!-- Calendar will be generated by JavaScript -->
            </div>
        </div>
        """, unsafe_allow_html=True)

elif st.session_state.current_page == "AI Smart Calendar":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # AI Smart Calendar (Main version)
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 AI Smart Calendar</h2>
            <div class="calendar-header">
                <div class="calendar-month">October 2025</div>
                <div class="calendar-nav">
                    <button onclick="changeMonth(-1)">‹</button>
                    <button onclick="changeMonth(1)">›</button>
                </div>
            </div>
            <div class="calendar-grid" id="calendarMain">
                <!-- Calendar will be generated by JavaScript -->
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Today's Schedule
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📋 Today's Schedule</h2>
            <div class="today-schedule">
                <div class="schedule-item">
                    <div class="schedule-time">10:00 AM</div>
                    <div class="schedule-task">System Fundamentals</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">01:00 PM</div>
                    <div class="schedule-task">Application Making</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">07:00 PM</div>
                    <div class="schedule-task">Rizal History</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">09:00 PM</div>
                    <div class="schedule-task">Review & Planning</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

elif st.session_state.current_page == "Focus Timer":
    st.markdown("""
    <div class="card">
        <div class="timer-container">
            <h2 class="card-title">⏱️ Focus Timer</h2>
            <div class="timer-motto">Focus now, succeed later!</div>
            <div class="timer-display" id="timerDisplay">25:00</div>
            <div class="timer-controls">
                <button class="timer-btn start" onclick="startTimer()">Start</button>
                <button class="timer-btn pause" onclick="pauseTimer()">Pause</button>
                <button class="timer-btn reset" onclick="resetTimer()">Reset</button>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif st.session_state.current_page == "Motivation Zone":
    st.markdown("""
    <div class="card">
        <div class="motivation-content">
            <h2 class="card-title">💪 Motivation Zone</h2>
            
            <div class="daily-quote">
                <div class="quote-text">
                    "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
                </div>
                <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
            </div>

            <div class="streak-motivation">
                <div class="streak-motivation-text">Day 3 Streak - Keep going! 🔥</div>
                <div>You're building amazing habits!</div>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-value">2</div>
                    <div class="stat-label">Tasks Completed</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">9</div>
                    <div class="stat-label">Total Study Time</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">87%</div>
                    <div class="stat-label">Focus Rate</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Goals Achieved</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# JavaScript for timer and calendar functionality
st.markdown("""
<script>
    // Timer functionality
    let timer;
    let timerRunning = false;
    let timerTime = 25 * 60; // 25 minutes in seconds
    
    function updateTimerDisplay() {
        const minutes = Math.floor(timerTime / 60);
        const seconds = timerTime % 60;
        const timerDisplay = document.getElementById('timerDisplay');
        if (timerDisplay) {
            timerDisplay.textContent = 
                `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
        }
    }
    
    function startTimer() {
        if (!timerRunning) {
            timerRunning = true;
            timer = setInterval(() => {
                if (timerTime > 0) {
                    timerTime--;
                    updateTimerDisplay();
                } else {
                    clearInterval(timer);
                    timerRunning = false;
                    alert('Focus session completed! 🎉');
                }
            }, 1000);
        }
    }
    
    function pauseTimer() {
        clearInterval(timer);
        timerRunning = false;
    }
    
    function resetTimer() {
        clearInterval(timer);
        timerRunning = false;
        timerTime = 25 * 60;
        updateTimerDisplay();
    }
    
    // Calendar functionality
    let currentDate = new Date();
    
    function generateCalendar(containerId) {
        const calendarGrid = document.getElementById(containerId);
        if (!calendarGrid) return;
        
        calendarGrid.innerHTML = '';
        
        // Add day headers
        const days = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
        days.forEach(day => {
            const dayElement = document.createElement('div');
            dayElement.className = 'calendar-day header';
            dayElement.textContent = day;
            calendarGrid.appendChild(dayElement);
        });
        
        const year = currentDate.getFullYear();
        const month = currentDate.getMonth();
        
        // Get first day of month and number of days
        const firstDay = new Date(year, month, 1).getDay();
        const daysInMonth = new Date(year, month + 1, 0).getDate();
        const today = new Date();
        
        // Add empty cells for days before first day of month
        for (let i = 0; i < firstDay; i++) {
            const emptyDay = document.createElement('div');
            emptyDay.className = 'calendar-day other-month';
            const prevMonthDays = new Date(year, month, 0).getDate();
            emptyDay.textContent = prevMonthDays - firstDay + i + 1;
            calendarGrid.appendChild(emptyDay);
        }
        
        // Add days of the month
        for (let day = 1; day <= daysInMonth; day++) {
            const dayElement = document.createElement('div');
            dayElement.className = 'calendar-day';
            dayElement.textContent = day;
            
            // Check if this day is today
            if (year === today.getFullYear() && month === today.getMonth() && day === today.getDate()) {
                dayElement.classList.add('today');
            }
            
            calendarGrid.appendChild(dayElement);
        }
        
        // Fill remaining cells with next month days
        const totalCells = 42; // 6 rows x 7 days
        const remainingCells = totalCells - (firstDay + daysInMonth);
        for (let i = 1; i <= remainingCells; i++) {
            const nextMonthDay = document.createElement('div');
            nextMonthDay.className = 'calendar-day other-month';
            nextMonthDay.textContent = i;
            calendarGrid.appendChild(nextMonthDay);
        }
        
        // Update month display
        const monthDisplay = document.querySelector('.calendar-month');
        if (monthDisplay) {
            monthDisplay.textContent = 
                currentDate.toLocaleString('default', { month: 'long', year: 'numeric' });
        }
    }
    
    function changeMonth(direction) {
        currentDate.setMonth(currentDate.getMonth() + direction);
        // Update both calendars if they exist
        generateCalendar('dashboardCalendar');
        generateCalendar('calendarMain');
    }
    
    // Initialize
    document.addEventListener('DOMContentLoaded', function() {
        generateCalendar('dashboardCalendar');
        generateCalendar('calendarMain');
        updateTimerDisplay();
    });
</script>
""", unsafe_allow_html=True)
