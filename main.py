from agents.seo_agent import create_seo_agent


# Execute the agent
def run_seo_analysis():
    """Run SEO analysis immediately"""
    agent = create_seo_agent()
    
    analysis_request = {
        "messages": [{
            "role": "user",
            "content": """Perform a complete SEO analysis for https://www.ritumbhararesort.com/:
            
1. First, fetch the website content and analyze its current topics
2. Then search for related keywords to see current rankings
3. Identify 5-10 keyword opportunities (gaps and expansion opportunities)
4. Send detailed recommendations to crce.9891.ce@gmail.com.com with:
   - Current ranking keywords
   - Top opportunity keywords to target
   - Content gaps to address
   - Priority recommendations for quick wins
   
Please be thorough and provide actionable insights."""
        }]
    }
    
    print("Starting comprehensive SEO analysis...")
    print("-" * 70)
    
    try:
        result = agent.invoke(analysis_request)
        
        final_message = result["messages"][-1]
        print("\nSEO Analysis Complete:")
        print(final_message.content)
        
    except Exception as e:
        print(f"Error during analysis: {str(e)}")


if __name__ == "__main__":
    run_seo_analysis()
