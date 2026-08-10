from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)


def run_research_pipeline(topic: str, on_stage_change=None) -> dict:
    state = {}
    def update_stage(stage):
        if on_stage_change:
            on_stage_change(stage)


    # Step 1: Search
    print("\n" + "=" * 50)
    print("STEP 1 - Search Agent")
    print("=" * 50)

    search_agent = build_search_agent()

    search_result = search_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Find recent, reliable and detailed information "
                        f"about: {topic}"
                    ),
                }
            ]
        }
    )

    state["search_results"] = search_result["messages"][-1].content

    print("\nSearch Results:\n")
    print(state["search_results"])

    # Step 2: Reader
    print("\n" + "=" * 50)
    print("STEP 2 - Reader Agent")
    print("=" * 50)

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Based on the following search results about "
                        f"'{topic}', pick the most relevant URL and scrape "
                        f"it for deeper content.\n\n"
                        f"Search Results:\n"
                        f"{state['search_results'][:800]}"
                    ),
                }
            ]
        }
    )

    state["scraped_content"] = reader_result["messages"][-1].content

    print("\nScraped Content:\n")
    print(state["scraped_content"])

    # Step 3: Writer
    print("\n" + "=" * 50)
    print("STEP 3 - Writer")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke(
        {
            "topic": topic,
            "research": research_combined,
        }
    )

    print("\nFinal Report:\n")
    print(state["report"])

    # Step 4: Critic
    print("\n" + "=" * 50)
    print("STEP 4 - Critic")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke(
        {
            "report": state["report"],
        }
    )

    print("\nCritic Report:\n")
    print(state["feedback"])


    update_stage("Complete")

    return state


if __name__ == "__main__":
    topic = input("\nEnter a research topic: ")

    if topic.strip():
        run_research_pipeline(topic)
    else:
        print("Please enter a valid topic.")