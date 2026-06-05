from langgraph.checkpoint.memory import InMemorySaver  



def get_memory():
    memory = InMemorySaver()
    return memory