# Indian Stock Market Analysis

Perform comprehensive Indian stock analysis with **MANDATORY DATA ACCURACY PROTOCOLS**:

## 🎯 Phase 1: Real-Time Market Data Collection (CRITICAL)

**MANDATORY REQUIREMENTS - ZERO TOLERANCE FOR INACCURACY:**

1. **NIFTY 50 Index Verification:**
   - Fetch CURRENT NIFTY 50 closing value for TODAY's session
   - Get exact daily change in points and percentage
   - Verify 52-week high/low range
   - Cross-reference across minimum 2 NSE sources
   - **NEVER use estimated or placeholder index values**

2. **Live Stock Price Collection:**
   - Get REAL-TIME prices for all analyzed stocks from NSE
   - Fetch current market capitalization figures
   - Verify 52-week high/low ranges for each stock
   - Cross-check trading volumes and price movements
   - **PROHIBITED: Using estimated prices like "₹5,000 (est.)"**

3. **Market Context Analysis:**
   - Analyze TODAY's trending economic news affecting Indian markets
   - Identify current sector rotation patterns and performance
   - Assess key market drivers (GST policies, global cues, FII activity)
   - Validate sector performance claims with actual market data

## 📊 Phase 2: Technical & Fundamental Analysis

**Multi-Parameter Analysis Requirements:**

1. **Technical Indicators (Live Data Only):**
   - Calculate RSI, MACD, Moving Averages using current prices
   - Identify support/resistance levels with volume confirmation
   - Determine precise entry, exit, and stop-loss levels
   - Validate risk-reward ratios (minimum 3:1 preferred)

2. **Stock Selection Criteria:**
   - Screen top 10 trending NSE stocks based on multiple factors
   - Apply fundamental analysis (PE ratios, market cap growth, sector position)
   - Select final 5 recommendations with clear BUY/SELL/HOLD ratings
   - Provide star ratings (1-5 stars) and position sizing guidance

## 🔄 Phase 3: Analysis Execution & Validation

**MANDATORY EXECUTION SEQUENCE:**

1. **Pre-Analysis Setup:**
   - Create comprehensive todo list for tracking progress
   - Verify market is open/closed and adjust data collection accordingly
   - Check `/stocks/analysis-YYYY-MM-DD.md` for existing analysis

2. **Data Accuracy Validation Checklist:**
   - [ ] NIFTY 50 current value verified from live NSE sources
   - [ ] All stock prices cross-referenced (minimum 2 sources)  
   - [ ] Market cap and 52W ranges confirmed as current
   - [ ] Technical indicators calculated using live price data
   - [ ] All percentage changes and monetary figures validated
   - [ ] Sector performance claims backed by market data

3. **Launch Stock-Analyst Subagent:**
   ```
   Use Task tool with subagent_type: "stock-analyst" 
   Prompt: "Perform independent verification of all price data and technical analysis calculations for the recommended stocks. Cross-validate NIFTY index data and ensure all entry/exit levels are realistic based on current market conditions."
   ```

4. **Report Generation & Quality Assurance:**
   - Save analysis to `/stocks/analysis-YYYY-MM-DD.md`
   - Update `/stocks/analysis-history.md` with verified data
   - Include accurate IST timestamp with timezone
   - Perform final accuracy check against live market data

## ⚠️ CRITICAL ERROR PREVENTION

**SYSTEM REQUIREMENTS:**
- **REJECT ANALYSIS** if live data cannot be verified
- **FLAG DISCREPANCIES** between multiple data sources  
- **VALIDATE CONSISTENCY** with previous day's analysis
- **ENSURE REALISM** of all price targets and stop-losses

**PROHIBITED PRACTICES:**
- Using outdated or previous session data
- Publishing estimated or placeholder values
- Skipping cross-verification steps
- Proceeding without subagent validation

## 📈 Expected Deliverables

**Final Analysis Report Must Include:**
1. **Executive Summary** with verified NIFTY 50 performance
2. **Top 5 Stock Recommendations** with live prices and precise entry/exit levels
3. **Risk Management Guidelines** with position sizing
4. **Market Analysis** based on current session data
5. **Investment Timeline** with monitoring triggers

**Quality Standards:**
- All monetary figures in Indian Rupees (₹) with correct formatting
- Professional-grade accuracy suitable for investment decisions  
- Clear justification for all recommendations with multi-parameter backing
- Consistency with established technical and fundamental analysis principles

**FINAL MANDATE:** This analysis will be used for real investment decisions. Absolute data accuracy is non-negotiable. Any discrepancies or estimated values will result in analysis rejection and restart.
