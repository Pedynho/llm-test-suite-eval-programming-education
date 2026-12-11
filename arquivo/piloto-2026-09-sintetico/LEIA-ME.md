# Piloto de set/2026 — corpus sintético (arquivado em 16/11/2026)

- Exercício `top_k` com 14 submissões **sem origem registrada**. Verificado em 16/11/2026:
  nenhuma coincide com as 526 submissões da question_5 do Refactory; o enunciado e a
  assinatura (`nums`, *type hints*, uso de `sorted`) diferem do Refactory. Tratar como
  submissões construídas, **não** como defeitos reais de estudantes.
- Suítes: 3 Claude + 3 DeepSeek; modelo exato, temperatura e data **não registrados**.
- Resultados em `resultados/` (p da correlação parcial já com gl = n − 3: 0,247).
- Substituído pelo piloto com a question_5 real do Refactory (Claude Opus 5.5 + DeepSeek).
- Reexecutar: `PIPELINE_RAIZ=tcc-piloto/arquivo/piloto-2026-09-sintetico python scripts/0X_....py`
