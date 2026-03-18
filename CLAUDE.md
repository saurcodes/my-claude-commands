## Stock Analysis Protocol

The `/analyse-stock` command will perform comprehensive analysis with **MANDATORY ACCURACY REQUIREMENTS**:

### 🎯 Core Analysis Steps

1. **Real-Time Data Collection (CRITICAL)**
   - Fetch CURRENT NIFTY 50 index value, daily change, and percentage
   - Get LIVE stock prices for all recommended securities from NSE
   - Verify 52-week high/low ranges and market capitalizations
   - Cross-reference multiple sources for data accuracy
   - **NEVER use estimated or placeholder prices**

2. **Market Context Analysis**
   - Analyze trending economic news affecting Indian markets
   - Identify sector rotation patterns and performance
   - Assess key market drivers (GST, policy changes, global cues)
   - Evaluate FII/DII activity and sentiment indicators

3. **Technical & Fundamental Analysis**
   - Apply multi-parameter analysis (RSI, MACD, Moving Averages)
   - Calculate precise entry, exit, and stop-loss levels
   - Determine risk-reward ratios (minimum 3:1 preferred)
   - Validate support/resistance levels with volume analysis

4. **Stock Selection & Recommendations**
   - Select top 5 stocks based on multiple screening criteria
   - Provide clear BUY/SELL/HOLD ratings with star ratings
   - Include position sizing guidelines (risk management)
   - Set monitoring triggers and review timelines

### 📊 Data Accuracy Standards

**MANDATORY VERIFICATION:**
- All stock prices must be fetched from live NSE sources
- NIFTY 50 index data must include exact closing value and daily change
- Market cap figures must be current as of analysis date
- 52-week ranges must be verified and up-to-date
- Cross-check data across minimum 2 independent sources

**PROHIBITED PRACTICES:**
- Using estimated prices (e.g., "₹5,000 (est.)")
- Placeholder values or rounded figures
- Outdated market data or previous session data
- Unverified technical indicator values

### 🔄 Analysis Output Requirements

1. **Save Analysis Report**
   - File: `/stocks/analysis-YYYY-MM-DD.md`
   - Include accurate timestamp with timezone
   - Update `/stocks/analysis-history.md` with summary

2. **Data Validation Checklist**
   - [ ] NIFTY 50 current value verified
   - [ ] All stock prices cross-referenced
   - [ ] Technical indicators calculated correctly
   - [ ] Risk-reward ratios validated
   - [ ] Market cap and 52W ranges confirmed

3. **Launch Stock-Analyst Subagent**
   - Use specialized agent for complex multi-parameter analysis
   - Ensure independent verification of all price data
   - Cross-validate technical analysis calculations

### ⚠️ Error Prevention Protocol

**Before Publishing Analysis:**
1. Verify each stock price against NSE live data
2. Confirm NIFTY index matches current session
3. Validate all percentage calculations
4. Cross-check market capitalization figures
5. Ensure stop-loss and target levels are realistic

**Quality Assurance:**
- Compare with previous day's analysis for consistency
- Verify sector performance claims with market data
- Validate news-driven market narratives with sources
- Ensure all monetary figures use correct currency symbols

The system intelligently adapts to track what matters while maintaining absolute data accuracy for this critical financial analysis project.

## Calendar Productivity Analysis Protocol

The `/calendar-productivity-analyzer` command will analyze your daily productivity patterns and meeting time allocation from your Outlook calendar:

### 🎯 Core Analysis Features

1. **Calendar Data Analysis**
   - Analyze Outlook calendar for specified time periods
   - Break down productive hours vs meeting time allocation
   - Identify daily productivity patterns and trends
   - Calculate meeting density and distribution throughout the day

2. **Productivity Insights**
   - Track daily productive hours compared to meeting time
   - Identify optimal productive time blocks
   - Analyze meeting overlap and scheduling efficiency
   - Provide recommendations for schedule optimization

3. **Time Allocation Reports**
   - Generate detailed breakdowns of time usage
   - Compare productivity metrics across different days/weeks
   - Highlight patterns in meeting vs focused work time
   - Suggest improvements for better time management

### 🔄 Usage

When `/calendar-productivity-analyzer` is invoked, the system will:
1. Launch the calendar-productivity-analyzer agent
2. Connect to your Outlook calendar
3. Analyze the requested time period
4. Provide comprehensive productivity insights and recommendations