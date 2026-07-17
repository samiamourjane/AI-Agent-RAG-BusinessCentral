from graph import graph

question = input("Enter your question: ")

result = graph.invoke(
    {
        "question": question,
        "documents": [],
        "answer": ""
    },
    config={
        "configurable": {
            "thread_id": "session1"
        }
    }
)

print("\n===== ANSWER =====\n")
print(result["answer"])

print(graph.get_graph().draw_mermaid())

graph.get_graph().print_ascii()