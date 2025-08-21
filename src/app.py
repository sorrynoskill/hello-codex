from fastapi import FastAPI

app = FastAPI(title="MDMI")

# Endpoint minim de health
@app.get("/health")
def health():
    return {"status": "ok"}

# (opțional) homepage scurtă
@app.get("/")
def root():
    return {"app": "mdmi", "docs": "/docs"}

# Include routerele dacă există (nu dăm eroare dacă lipsesc)
try:
    from .routers import strategy
    app.include_router(strategy.router)
except Exception:
    pass

try:
    from .routers import system
    app.include_router(system.router)
except Exception:
    pass
