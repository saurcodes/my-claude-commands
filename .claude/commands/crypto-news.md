# Crypto News

Provide daily brief crypto analysis by:

1. First, Web search on X.com based on my portfolio tokens given in ./crypto-news/my-portfolio.md
2. Based on your search, categorize news by high to low priority.
3. Give title, description and source link for those news.
4. After receiving data:
    - Read previous day from `/crypto-news/news-brief-YYYY-MM-DD.md` if it exists
    - Update news brief with new data
    - Launch crypto-analysis subagent for analysis
    - Save report to `/crypto-news/analysis-YYYY-MM-DD.md`

IMPORTANT: Do NOT use generic templates. Discover what's relevant for THIS portfolio specifically.