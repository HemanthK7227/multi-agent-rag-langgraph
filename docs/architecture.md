# Architecture Notes

## LangGraph State Machine

State flows linearly through 4 agent nodes:
retriever → summarizer → fact_checker → citation → END

Each agent receives the full ResearchState, updates it, and passes it forward.
The `agents_used` field uses Annotated[List, operator.add] to accumulate agent names.

## Why LangGraph over plain LangChain?

- Explicit state management between agents
- Easy to add conditional edges (e.g. retry if fact_check_score < 0.6)
- Built-in support for cycles and loops
- Persistent checkpointing for long-running research

## Scaling Considerations

- Add Redis checkpointer for persistent multi-turn memory
- Use conditional edges to retry retrieval if confidence < threshold
- Deploy on AWS Lambda with Step Functions for serverless orchestration
- Replace FAISS with Pinecone for cloud-scale vector search
