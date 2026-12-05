from fastapi import FastAPI

app = FastAPI(
    title="Paróquia Sagrada Família",
    description="API do site da Paróquia Sagrada Família, Cajazeiras (PB).",
    version="0.1.0",
)


@app.get("/health", tags=["infra"])
def health() -> dict[str, str]:
    return {"status": "ok"}
