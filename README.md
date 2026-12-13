# AI Engineering ·


> 🎯 **Objetivo :** pasar de "llamar a un LLM" a construir **sistemas de IA de nivel producción**: clientes asíncronos, cadenas, RAG, agentes y multi-agentes, expuestos con una API y con trazas para monitorearlos.

---

## 🗓️ Cronograma

| # | Fecha | Tema | Pre-entrega | Carpeta |
|---|---|---|---|---|
| 1 | Mié 9 dic | La interfaz base: conexión y abstracción de LLMs | PE1 · Cliente de LLM robusto y asíncrono | [`CLASE_01`](./CLASE_01) |
| 2 | Mié 16 dic | Encadenamiento lógico con LangChain (LCEL) | PE2 · Pipeline de procesamiento validado | `CLASE_02` |
| — | 23 y 30 dic | 🎄 Sin clase (fiestas) | | |
| 3 | Mié 6 ene | Persistencia de datos y bases vectoriales (ChromaDB) | PE3 · RAG local | `CLASE_03` |
| 4 | Mié 13 ene | RAG avanzado y escalable con Pinecone | PE4 · RAG en la nube | `CLASE_04` |
| 5 | Mié 20 ene | Agentes con LangGraph | PE5 · Agente cíclico con memoria persistente | `CLASE_05` |
| 6 | Mié 27 ene | Sistemas multi-agente | PE6 · Orquestador multi-agente | `CLASE_06` |
| 7 | Asincrónico | Producción: observabilidad, costos y despliegue | PE7 · API de producción y monitoreo | — |
| 8 | Asincrónico | Capstone | 🏁 Entrega final | — |

> Las fechas son en horario de Argentina. Los módulos 7 y 8 no tienen clase en vivo: los presentamos al final de la clase 6.

---

## 📚 Temario

### Clase 01 · La interfaz base: conexión y abstracción de LLMs
- Programación asíncrona con `asyncio`: corrutinas, event loop, `gather`, `timeout`
- Consumir una API externa async con `httpx` (PokeAPI)
- SDKs oficiales de **OpenAI** y **Anthropic**: respuesta normal y streaming
- Validación y configuración con **Pydantic** y `pydantic-settings` (`.env`, `SecretStr`)
- Abstracción de clientes (interface común) y patrón **Factory**
- Cliente **Mock** para practicar sin keys ni costo
- Resiliencia: timeouts, reintentos y backoff exponencial

### Clase 02 · Encadenamiento lógico con LangChain
- Qué es LangChain y cuándo conviene usarlo
- Cadenas con **LCEL** y *runnables* (`prompt | modelo | parser`)
- Plantillas de prompts y parsers de salida
- Salida estructurada y validada con Pydantic
- Resiliencia en cadenas: reintentos y *fallbacks*

### Clase 03 · Persistencia de datos y bases vectoriales
- **Embeddings** y similitud semántica
- Estrategias de **chunking** y preprocesamiento de documentos
- Base vectorial local con **ChromaDB**: crear, leer, actualizar y borrar
- Primer **RAG** (Retrieval-Augmented Generation): buscar contexto y responder con él

### Clase 04 · RAG avanzado y Pinecone
- **Pinecone Serverless**: base vectorial en la nube
- Ingesta masiva de documentos y metadatos
- Filtros por metadatos y búsqueda híbrida
- Métricas para evaluar la calidad de la recuperación

### Clase 05 · Agentes con LangGraph
- Grafos: **nodos, aristas y estado**
- **Tool calling**: darle herramientas al modelo
- Ciclo **ReAct** (razonar → actuar → observar)
- Memoria persistente con **checkpoints**

### Clase 06 · Sistemas multi-agente
- Topologías: colaboración vs jerarquía
- Patrón **Supervisor**: un agente que delega en especialistas
- Estado compartido y comunicación entre agentes
- Presentación de los módulos 7 y 8

### Módulo 7 · Producción (asincrónico)
- Observabilidad y trazas con **Arize Phoenix** / **LangSmith**
- API con **FastAPI** y caché/colas con **Redis**
- Control de costos y *human in the loop*

### Módulo 8 · Capstone (asincrónico)
- Integración de todo lo anterior en un único sistema

---

## 🏁 Entrega final · Intelligence System

Un repositorio de GitHub que integre:

- **RAG** sobre tus documentos
- **Agentes con supervisor** en LangGraph, con memoria (checkpointer)
- Una **API con FastAPI**
- **Trazas** con Phoenix o LangSmith
- **Pydantic** y **async** en todo el proyecto
- Que se levante con **un solo comando** (Docker Compose o `run.sh`)
- Un `README.md` con el **diagrama del grafo**

No hace falta subirlo a la nube ni armar CI/CD.

---

## 🛠️ Qué necesitás para seguir el curso

| Herramienta | Para qué | Desde |
|---|---|---|
| **Python 3.12+** | Todo el curso | Clase 01 |
| **VS Code** + extensión *Python* | Editor | Clase 01 |
| **Git** + cuenta de **GitHub** | Subir las entregas | Clase 01 |
| API key de **OpenAI** y/o **Anthropic** | Llamar a los modelos (hay modo `mock` gratis) | Clase 01 |
| Cuenta de **Pinecone** (plan gratuito) | Base vectorial en la nube | Clase 04 |
| **Docker** | Levantar la entrega final con un comando | Módulo 7 |

> 💡 Las API keys tienen costo (mínimo 5 USD de crédito). Con los modelos chicos que usamos, alcanza de sobra para todo el curso.

---

## 📂 Cómo está organizado

```
COM-102140/
├── README.md        ← este archivo
├── CLASE_01/        ← código de la clase 1 + su README
├── CLASE_02/
└── ...
```

Cada clase es un proyecto independiente, con su propio `.venv`, `requirements.txt` y `.env`:

```bash
cd CLASE_01
python -m venv .venv
.\.venv\Scripts\Activate.ps1      # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env            # Windows  (Mac/Linux: cp .env.example .env)
```

🔒 **Nunca subas tu `.env`** ni pegues tus API keys en el código, en capturas o en el chat.
