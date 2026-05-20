from agents import build_search_agent,build_reader_agent,writer_chian,critic_chian

def run_research_pipeline(topic : str) -> dict:

    state = {}

    #search agent working 
    print("\n"+" ="*50)
    print("step 1 - search agent is working...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
    "messages": [
        ("human", f"Find recent, reliable and detailed information about: {topic}")
    ]
})

    state["search_results"]=search_result['messages'][-1].content

    print("\n search result",state['search_results'])

    #step 2 reader agent
    print("\n"+" ="*50)
    print("step 2 - reader agent is scraping. top resources...")
    print("="*50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
    "messages": [
        (
            "human",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )
    ]
})

    state['scraped_content'] = reader_result['messages'][-1].content

    print("\nscraped content: \n",state['scraped_content'])

    #step 3 writer chain
    print("\n"+" ="*50)
    print("step 3 - writer is drafting the report...")
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']}\n\n"
        f"DETAILED SCRAPPED CONTENT : \n{state['scraped_content']}"
    )

    state["report"] = writer_chian.invoke ({
        "topic" : topic,
        "research" : research_combined
    })

    print("\n Final Report\n",state['report'])

    #critic report
    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report...")
    print("="*50)

    state["feedback"] = critic_chian.invoke({
        "report" : state['report']
    })

    print("\n Critic Report \n", state['feedback'])

    return state

if __name__ == "__main__":
    topic = input ("\n Enter the research topic : ")
    run_research_pipeline(topic)
