# Synthgraph

Synthgraph extracts source-linked scientific concepts from materials papers for alignment with GEMD and the materials-science ontology.

## Paper extraction

Open [the master notebook](notebooks/master_pipeline.ipynb) from a kernel with the dependencies in `requirements.txt`. Select a PDF from `data/publications/`, inspect the Docling layout and evidence routing, then run the offline GEMD-inspired Profile A projection. The notebook saves the complete pre-LLM package, experiment records and provisional concept alignments under `data/extractions/<paper_id>/`. The bundled v11 OWL and matching v7 indexes supply the class hierarchy. Profile A JSON is an intermediate for GEMD alignment.

The alignment review lists concepts with direct mapping candidates, concepts with reference hints only, and unmapped concepts alongside their source evidence IDs.

## Layout

| Path | Purpose |
|------|---------|
| `ontology/` | `.owl` files + `slice_manifest.json` (edit in Protégé) |
| `feder-graph/` | Existing graph export (`nodes`/`relationships` jsonl) |
| `notebooks/` | Class notebooks (chunking, OpenAI extraction) |
| `data/publications/` | Source publications (not committed — see `checksums.json`) |
| `src/ontology_loader.py` | owlready2 → Neo4j schema |
| `src/extract.py` | OpenAI entity/relationship extraction |
| `src/load_graph.py` | Writes extracted triples into Neo4j |
| `src/api.py` | FastAPI wrapping the query functions |
| `src/chatbot.py` | LLM that calls the API as tools |
| `scripts/` | One-off transfer/restore scripts |
| `checksums.json` | Checksums of data files |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env        # then fill in your values
docker compose up -d        # local Neo4j at http://localhost:7474
```

## Run the API

```bash
uvicorn src.api:app --reload
```
