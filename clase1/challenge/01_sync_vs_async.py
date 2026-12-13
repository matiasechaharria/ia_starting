"""Demo 1 · El mismo trabajo, en modo síncrono y en modo asíncrono.

Simulamos 3 llamadas que tardan 2 segundos cada una (como pedirle algo a un LLM).
Al final, un bonus con una API real: PokeAPI.
Correr:  pip install httpx
         python 01_sync_vs_async.py
"""

import asyncio
import time

import httpx  # solo para el bonus de PokeAPI (pip install httpx)


# ---------- Versión SÍNCRONA: una llamada detrás de otra ----------
def llamar_sync(nombre):
    time.sleep(2)  # espera 2 s y BLOQUEA todo el programa
    return f"{nombre} listo"


def main_sync():
    inicio = time.time()
    for nombre in ["llamada 1", "llamada 2", "llamada 3"]:
        print(llamar_sync(nombre))
    print(f"SYNC tardó {time.time() - inicio:.1f} s\n")  # ~6 s


# ---------- Versión ASÍNCRONA: las tres esperan a la vez ----------
async def llamar_async(nombre):
    await asyncio.sleep(2)  # espera 2 s pero deja que otras tareas avancen
    return f"{nombre} listo"


async def main_async():
    inicio = time.time()
    # gather = Promise.all: lanza las 3 juntas y espera a que terminen todas
    resultados = await asyncio.gather(
        llamar_async("llamada 1"),
        llamar_async("llamada 2"),
        llamar_async("llamada 3"),
    )
    print(resultados)
    print(f"ASYNC tardó {time.time() - inicio:.1f} s")  # ~2 s


# ---------- Bonus: lo mismo, pero con una API REAL (PokeAPI) ----------
# PokeAPI es pública y gratis: no necesita API key.
# httpx es el "fetch / axios" de Python, con soporte async. Se instala con: pip install httpx


async def buscar_pokemon(nombre):
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"  # la dirección a consultar
    async with (
        httpx.AsyncClient() as cliente
    ):  # abre un cliente HTTP (y lo cierra al terminar)
        respuesta = await cliente.get(
            url
        )  # hace el GET y espera la respuesta SIN bloquear
    datos = respuesta.json()  # convierte el JSON en un diccionario de Python
    tipo = datos["types"][0]["type"]["name"]  # el primer tipo del pokémon
    return f"{datos['name']} · tipo {tipo} · {datos['weight'] / 10} kg"  # weight viene en hectogramos


async def main_pokemon():
    pikachu = await buscar_pokemon("pikachu")  # una sola llamada
    print(pikachu)  # pikachu · tipo electric · 6.0 kg

    # Tres pokémon a la vez con gather: tarda casi lo mismo que uno solo
    equipo = await asyncio.gather(
        buscar_pokemon("pikachu"),
        buscar_pokemon("charmander"),
        buscar_pokemon("bulbasaur"),
    )
    print(equipo)


main_sync()
asyncio.run(main_async())  # asyncio.run: arranca el event loop y ejecuta la corrutina
asyncio.run(main_pokemon())
