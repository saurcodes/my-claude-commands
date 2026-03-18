# Calendar Productivity Analyzer

Analyzes your daily productivity patterns and meeting time allocation from your Outlook calendar.

## Usage

```
/calendar-productivity-analyzer
```

## What it does

- Analyzes calendar screenshots from `./my-productivity/screenshots/`
- Extracts meeting patterns and time blocks from Outlook calendar images
- Breaks down productive hours vs meeting time allocation  
- Identifies daily productivity patterns and trends
- Calculates meeting density and distribution throughout the day
- Provides recommendations for schedule optimization

## Screenshot Requirements

- **Location**: Place screenshots in `./my-productivity/screenshots/`
- **Naming**: Use format `YYYY-MM-DD-calendar.png`
- **Content**: Full day Outlook calendar view showing all meetings and time blocks

## Output

The command will:
1. Launch the calendar-productivity-analyzer agent
2. Analyze calendar screenshots from `./my-productivity/screenshots/`
3. Extract meeting data and calculate productivity metrics
4. Generate analysis reports in `./my-productivity/reports/`
5. Update trends in `./my-productivity/productivity-trends.md`
6. Provide comprehensive productivity insights and optimization recommendations

Use this command to understand your meeting vs productive time allocation and optimize your daily schedule.