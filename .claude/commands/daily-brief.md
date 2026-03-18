# Daily Brief

Provide daily brief news by:

1. First, Web search current news based on my interest described in ./daily-news/my-interests.md
2. Based on your search, determine the most 10 relevant news.
3. Give title, description and source link for those news.
4. After receiving data:
    - Read previous day from `/daily-news/news-brief-YYYY-MM-DD.md` if it exists
    - Update news brief with new data
    - Launch daily-brief subagent for analysis
    - Save report to `/daily-news/analysis-YYYY-MM-DD.md`

IMPORTANT: Do NOT use generic templates. Discover what's relevant for THIS user based on their specific interests.