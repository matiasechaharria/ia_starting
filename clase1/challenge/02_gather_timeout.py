"""Demo 2 · Varias llamadas a la vez, con un límite de tiempo.

Tres "modelos" de mentira tardan distinto. Uno tarda demasiado y lo cortamos.
Correr:  python 02_gather_timeout.py
"""

import asyncio


async def preguntar(modelo, segundos):
    await asyncio.sleep(segundos)  # simula lo que tarda el modelo en responder
    return f"{modelo} respondió en {segundos} s"


async def preguntar_con_timeout(modelo, segundos):
    try:
        async with asyncio.timeout(2):  # si tarda más de 2 s, se corta
            return await preguntar(modelo, segundos)
    except TimeoutError:
        return f"{modelo} tardó demasiado (timeout)"


async def main():
    resultados = await asyncio.gather(
        preguntar_con_timeout("modelo_rapido", 0.5),
        preguntar_con_timeout("modelo_normal", 1.5),
        preguntar_con_timeout("modelo_lento", 5),  # este se corta a los 2 s
    )
    for r in resultados:
        print(r)
    # Tarda ~2 s en total: lo que tarda el más lento, cortado por el timeout


asyncio.run(main())
