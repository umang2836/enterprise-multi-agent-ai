import time
import uuid

from .normalizer import normalize
from .router import route
from .memory import SharedMemory
from .rag import LocalRAG
from .agents import (
    FinanceAgent,
    SupportAgent,
    ComplianceAgent,
    GeneralAgent,
)
from .validator import validate
from .audit import write_event
from .config import CONFIDENCE_REVIEW_THRESHOLD


class MultiAgentService:

    def __init__(self):
        self.memory = SharedMemory()
        self.rag = LocalRAG()

        self.agents = {
            "FinanceAgent": FinanceAgent(),
            "SupportAgent": SupportAgent(),
            "ComplianceAgent": ComplianceAgent(),
            "GeneralAgent": GeneralAgent(),
        }

    def process(
        self,
        input_type,
        content,
        metadata=None,
        session_id=None
    ):
        start = time.perf_counter()

        rid = str(uuid.uuid4())
        sid = session_id or str(uuid.uuid4())

        # Normalize input
        text = normalize(input_type, content)

        # Store user message in shared memory
        self.memory.add(sid, "user", text)

        # Route request to specialized agent
        decision = route(text)

        # Retrieve relevant enterprise knowledge
        retrieved = self.rag.retrieve(text, 3)

        context = "\n\n".join(
            f"[{r['source']}]\n{r['text']}"
            for r in retrieved
        )

        sources = [
            r["source"]
            for r in retrieved
        ]

        # Calculate retrieval confidence
        retrieval = max(
            [r["score"] for r in retrieved],
            default=0
        )

        # Combine routing confidence and retrieval confidence
        confidence = min(
            0.99,
            decision.confidence * 0.75
            + min(retrieval, 1) * 0.25
        )

        # Retrieve recent conversation memory
        memory = "\n".join(
            f"{m['role']}: {m['content'][:500]}"
            for m in self.memory.history(sid)[-4:]
        )

        # Generate response using selected agent
        response = self.agents[decision.agent].run(
            text,
            context,
            memory
        )

        # General queries do not require enterprise sources.
        # Specialized enterprise agents do require sources.
        requires_sources = decision.agent != "GeneralAgent"

        validation = validate(
            response,
            sources,
            confidence,
            requires_sources
        )

        # Human review logic
        review = (
            confidence < CONFIDENCE_REVIEW_THRESHOLD
            or not validation["passed"]
            or (
                decision.agent == "ComplianceAgent"
                and "high-risk" in text.lower()
            )
        )

        if review:
            response += "\n\n[Human Review Recommended]"

        # Store assistant response in shared memory
        self.memory.add(
            sid,
            "assistant",
            response
        )

        # Calculate latency
        latency = round(
            (time.perf_counter() - start) * 1000,
            2
        )

        # Final response
        result = {
            "request_id": rid,
            "session_id": sid,
            "input_type": input_type,
            "agent": decision.agent,
            "intent": decision.intent,
            "response": response,
            "confidence": round(confidence, 3),
            "human_review": review,
            "retrieved_sources": sources,
            "validation": validation,
            "latency_ms": latency,
        }

        # Audit logging
        write_event({
            k: result[k]
            for k in [
                "request_id",
                "session_id",
                "input_type",
                "agent",
                "intent",
                "confidence",
                "human_review",
                "latency_ms",
            ]
        })

        return result