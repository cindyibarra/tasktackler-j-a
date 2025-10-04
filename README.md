# Task Tackler - Streamlit Version

A modern, interactive task management and productivity application built with Streamlit, designed to help students and professionals stay organized and motivated.

## Features

- **Dashboard**: Overview of upcoming deadlines, study history, and weekly study hours
- **AI Smart Calendar**: Interactive calendar with monthly navigation
- **Focus Timer**: Pomodoro-style timer for focused work sessions
- **Motivation Zone**: Daily quotes, streak tracking, and achievement statistics

## Installation

1. **Clone or download the project files**
   ```bash
   # Make sure you have the following files:
   # - app.py
   # - requirements.txt
   # - README.md
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

## Usage

### Navigation
- Use the sidebar menu to switch between different sections
- The current page is highlighted in purple
- All sections maintain the same visual design and functionality

### Dashboard
- View upcoming deadlines with color-coded urgency badges
- Track your study history in a clean table format
- Monitor weekly study hours with an interactive grid
- Access a mini calendar for quick date reference

### AI Smart Calendar
- Navigate between months using the arrow buttons
- Today's date is highlighted in blue
- View your daily schedule in the right panel
- Calendar automatically updates when switching months

### Focus Timer
- Start, pause, and reset the 25-minute Pomodoro timer
- Timer displays in large, easy-to-read format
- Get completion notifications when sessions finish
- Perfect for maintaining focus during study sessions

### Motivation Zone
- Read daily inspirational quotes
- Track your current streak and progress
- View achievement statistics
- Stay motivated with visual progress indicators

## Customization

The application uses custom CSS styling that closely matches the original HTML design. You can modify:

- Colors and gradients in the CSS section
- Timer duration (currently set to 25 minutes)
- Sample data for deadlines, study history, and statistics
- Calendar behavior and styling

## Technical Details

- **Framework**: Streamlit 1.28.1
- **Styling**: Custom CSS with Google Fonts
- **JavaScript**: Embedded for timer and calendar functionality
- **Layout**: Responsive grid system
- **Icons**: Unicode emoji icons for cross-platform compatibility

## Browser Compatibility

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. **Dependencies not installing**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **JavaScript not working**
   - Ensure you're using a modern browser
   - Check browser console for errors
   - Try refreshing the page

### Performance

- The app is optimized for smooth performance
- Timer updates every second
- Calendar regenerates only when needed
- All styling is cached for faster loading

## File Structure

```
project/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── jastinemae.html    # Original HTML version (for reference)
```

## Contributing

Feel free to modify and enhance the application:

1. Add new features to existing sections
2. Create additional pages or functionality
3. Improve the visual design
4. Add data persistence (database integration)
5. Implement user authentication

## License

This project is open source and available under the MIT License.

---

**Note**: This Streamlit version maintains the exact same visual output and functionality as the original HTML file while providing the benefits of a Python-based web application framework.
