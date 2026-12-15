"""Ejercicio · Varias llamadas a la vez, con un límite de tiempo.

Configuración Inicial: Crea un entorno con Python 3.12+.
Simulación de Llamadas: Define tres corrutinas async def que simulen llamadas a diferentes modelos (por ejemplo, gpt_4_call, claude_3_call, local_llama_call). Cada una debe usar await asyncio.sleep() con diferentes tiempos de espera para simular latencia de red.
Orquestación: Implementa una función principal que dispare las tres llamadas simultáneamente usando asyncio.gather.
Resiliencia: Añade un asyncio.timeout de 2 segundos a la ejecución total. Si alguna llamada tarda más, el programa debe capturar la excepción y mostrar un mensaje de error sin detenerse.
Control de Flujo: Utiliza un asyncio.Semaphore para asegurar que, aunque intentes disparar 10 simulaciones de llamadas, solo 2 se ejecuten al mismo tiempo.

"""

import asyncio
import random
import time

MAX_TASK = 2  # máximo de tareas concurrentes
MAX_TIMEOUT = 2  # máximo de segundos que esperamos por cada tarea




# --- 1. Simulamos una llamada a la API de embeddings (tarea I/O-bound) ---
async def get_embedding(text: str, sem: asyncio.Semaphore) -> dict:
    async with sem:                              # respeta el límite de concurrencia
        latency = random.uniform(0.5, 2.5)       # latencia de red simulada
        try:
            async with asyncio.timeout(MAX_TIMEOUT):     # corta si tarda más de 2s
                await asyncio.sleep(latency)     # await, NO time.sleep (bloquearía el loop)
                return {"text": text, "dim": 1536, "ok": True}
        except TimeoutError:
            return {"text": text, "ok": False, "error": "timeout"}

# --- 2. Orquestador: dispara todas las tareas concurrentemente ---
async def embed_batch(texts: list[str]) -> list[dict]:
    sem = asyncio.Semaphore(MAX_TASK)                   # máximo 3 llamadas en paralelo
    tasks = [get_embedding(t, sem) for t in texts]
    return await asyncio.gather(*tasks, return_exceptions=True)

# --- 3. Punto de entrada ---
async def main():
    calls = [f"documento_{i}" for i in range(8)]
    inicio = time.perf_counter()
    resultados = await embed_batch(calls)
    elapsed = time.perf_counter() - inicio

    ok = [r for r in resultados if isinstance(r, dict) and r.get("ok")]
    fallidos = [r for r in resultados if isinstance(r, dict) and not r.get("ok")]

    print(f"Procesados OK: {len(ok)}/{len(calls)} en {elapsed:.2f}s")
    for f in fallidos:
        print(f"  Falló: {f['text']} -> {f['error']}")

if __name__ == "__main__":
    asyncio.run(main())
