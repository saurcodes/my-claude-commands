# Calendar Productivity Analysis

## Overview
Daily productivity analysis based on Outlook calendar screenshots to track meeting time vs productive hours.

## Workflow

### Daily Screenshots
1. Place calendar screenshots in `./screenshots/` directory
2. Use naming convention: `YYYY-MM-DD-calendar.png`
3. Include full day view showing all meetings and time blocks

### Analysis Process
- Screenshots are analyzed to extract meeting patterns
- Productive hours calculated as working hours minus meeting time
- Reports generated with insights and recommendations

## Directory Structure
```
my-productivity/
├── screenshots/           # Daily calendar screenshots
├── reports/              # Generated analysis reports  
├── README.md            # This file
└── productivity-trends.md # Historical trends summary
```

## Usage
Run `/calendar-productivity-analyzer` to analyze recent screenshots and generate productivity insights.