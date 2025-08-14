# BRAMS Social Media Analyzer - Upgrade to 1000+ Comments

## Overview
The social media analyzer has been significantly upgraded to scrape 1000+ comments/mentions instead of the previous 250-300 limit.

## Key Improvements

### 1. Enhanced Data Sources
- **Twitter**: Now scrapes up to 300 posts using 6 different search strategies
- **Reddit**: Enhanced to 300 posts using 10 different search endpoints and strategies
- **YouTube**: Improved to 250 videos with better scraping techniques and multiple queries
- **Instagram**: Upgraded to 200 posts with multiple search queries and regions
- **News**: Expanded to 300 articles using 8 search strategies across 4 regions
- **NEW: Forums**: Added StackOverflow, Quora, Medium, Dev.to (up to 100 posts)
- **NEW: Blogs**: Added blog post scraping from various platforms (up to 100 posts)

### 2. Multiple Search Strategies
Each platform now uses multiple search queries to capture diverse content:
- Product reviews and experiences
- Issues and complaints
- Support requests
- General opinions and recommendations
- Technical discussions
- User feedback

### 3. Geographic Diversity
- Multiple regions: US, UK, Canada, Australia
- Different language variants for broader coverage
- Regional news sources for comprehensive coverage

### 4. Advanced Deduplication
- URL-based deduplication
- Content hash-based duplicate detection
- Cross-platform duplicate identification
- Spam detection and filtering

### 5. Enhanced Error Handling
- Retry mechanisms for failed requests
- Rate limiting to avoid being blocked
- Robust error handling for each platform
- Graceful degradation when sources fail

### 6. New Platform Support
Added support for:
- **StackOverflow**: Technical discussions and issues
- **Quora**: Q&A and user experiences  
- **Medium**: Blog posts and articles
- **Dev.to**: Developer community posts
- **General Forums**: Various forum discussions
- **Blogs**: Independent blog posts and reviews

### 7. Improved UI/UX
- Real-time progress indicators
- Platform-specific collection summaries
- Enhanced filtering options
- New platform icons and styling
- Better data visualization

### 8. Performance Optimizations
- Parallel processing where possible
- Smart request throttling
- Optimized content processing
- Reduced memory usage

## Expected Results

### Before Upgrade:
- ~250-300 total comments/mentions
- 5 platforms (Twitter, Reddit, YouTube, Instagram, News)
- Limited search diversity
- Basic deduplication

### After Upgrade:
- **1000+ total comments/mentions**
- **7+ platforms** (including forums and blogs)
- **Multiple search strategies per platform**
- **Advanced deduplication and spam filtering**
- **Geographic diversity**
- **Real-time progress tracking**

## Platform Breakdown (Expected Volume):
- Twitter: ~300 posts
- Reddit: ~300 posts  
- YouTube: ~250 videos
- Instagram: ~200 posts
- News: ~300 articles
- Forums (SO, Quora, Medium, Dev.to): ~100 posts
- Blogs: ~100 posts
- **Total: ~1550+ unique mentions**

## Technical Improvements

### 1. Enhanced Scraper Functions
- Increased limits per platform
- Multiple search query strategies
- Better error handling and retries
- Rate limiting to avoid blocks

### 2. Improved Data Processing
- Advanced deduplication algorithms
- Content hash-based filtering
- Cross-platform duplicate detection
- Spam and promotional content filtering

### 3. Better User Experience
- Real-time progress indicators
- Platform-specific metrics
- Enhanced filtering and search
- Improved data visualization

### 4. New Dependencies
Added to requirements.txt:
- feedparser (RSS parsing)
- textblob (sentiment analysis)
- nltk (natural language processing)
- selenium (web scraping)
- webdriver-manager (Chrome driver management)
- groq (AI analysis)
- python-dateutil (date parsing)
- beautifulsoup4 (HTML parsing)
- lxml (XML parsing)

## Usage Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   streamlit run src/app.py
   ```

3. **Enter Brand/Keyword**: Use the sidebar to enter your brand or keyword

4. **Click "Analyze Brand Reputation"**: The system will now collect 1000+ mentions

5. **Monitor Progress**: Watch real-time progress indicators for each platform

6. **Filter Results**: Use the enhanced filtering options to view specific platforms or sentiments

## Performance Notes

- **Total Collection Time**: 2-5 minutes (depending on keyword popularity)
- **Memory Usage**: Optimized for large datasets
- **Rate Limiting**: Built-in delays to avoid API limits
- **Error Recovery**: Graceful handling of failed requests

## Future Enhancements

1. **API Integration**: Direct API access for faster data collection
2. **Real-time Monitoring**: Continuous monitoring capabilities
3. **Advanced Analytics**: Machine learning-based insights
4. **Custom Sources**: User-defined data sources
5. **Export Options**: Multiple export formats (PDF, Excel, JSON)

This upgrade significantly enhances the data collection capabilities while maintaining system stability and user experience.
