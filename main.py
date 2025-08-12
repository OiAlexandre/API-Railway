from fastapi import FastAPI, HTTPException
import os
import asyncpg

app = FastAPI()

# Lê a variável de ambiente DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("Variável de ambiente DATABASE_URL não definida.")

async def get_conn():
    return await asyncpg.connect(DATABASE_URL)

@app.get("/")
async def root():
    return {"status": "API rodando"}

@app.get("/clientes/{numero}")
async def get_cliente(numero: str):
    conn = await get_conn()
    try:
        row = await conn.fetchrow(
            """
            SELECT numero, nome, sobrenome
            FROM api_cadastro_cliente_teste
            WHERE numero = $1
            """,
            numero
        )
        if not row:
            raise HTTPException(status_code=404, detail="Cliente não encontrado")
        return dict(row)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        await conn.close()
