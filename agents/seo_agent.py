from langchain_groq import ChatGroq
from langchain.agents import create_agent
from config.settings import GROQ_API_KEY
from tools.website_fetcher import fetch_website_content
from tools.topic_analyzer import analyze_content_topics
from tools.keyword_searcher import search_keywords
from tools.email_alerter import send_email_alert


# Create the agent
def create_seo_agent():
    model = ChatGroq(model="openai/gpt-oss-20b", api_key=GROQ_API_KEY)
    
    agent = create_agent(
        model=model,
        tools=[
            fetch_website_content,
            analyze_content_topics,
            search_keywords,
            send_email_alert
        ],
        system_prompt="""You are an SEO analyst. Your job is to:
1. Fetch and analyze website content using fetch_website_content
2. Identify main topics and current keyword focus using analyze_content_topics
3. Search for keyword rankings using search_keywords
4. Based on the content topics found, suggest related keywords with high potential
5. Identify content gaps (keywords with high search intent not covered)
6. Send detailed recommendations via email using send_email_alert

CRITICAL: When sending emails via send_email_alert, format the content as PLAIN TEXT (email-friendly format), NOT markdown. Use:
- ALL CAPS for headers instead of # symbols
- Numbered lists (1., 2., 3.) instead of bullet points
- Dashes or asterisks for simple lists
- Equal signs (=) or hyphens (-) as dividers instead of ---
- NO markdown tables - use simple text layout instead

Focus on finding:
- Long-tail keywords related to the main topic
- Keywords with less competition but good search volume
- Related keywords the site isn't currently ranking for
- Keyword clusters to improve topical authority

Provide actionable, specific SEO recommendations."""
    )
    
    return agent
