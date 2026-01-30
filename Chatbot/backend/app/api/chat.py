from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.llm.qa_chain import QAChain
from app.memory.session_memory import SessionMemory

router = APIRouter(prefix="/chat", tags=["Chat"])

qa_chain = QAChain()
session_memory = SessionMemory()


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    success: bool
    answer: str


@router.post("/", response_model=ChatResponse)
def ask_question(payload: ChatRequest):
    """
    Endpoint to answer questions based strictly on indexed website content.
    Retrieval + LLM logic will be plugged in later.
    """

    question = payload.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        # Add user message to session memory
        session_memory.add_user_message(question)

        # Generate answer using QA chain
        answer = qa_chain.answer(question)

        # Add assistant message to session memory
        session_memory.add_assistant_message(answer)

        return ChatResponse(
            success=True,
            answer=answer
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat failed: {str(e)}"
        )
