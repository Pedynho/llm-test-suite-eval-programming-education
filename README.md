# O *mutation score* prediz a eficácia de suítes de teste geradas por LLMs?

Código, dados e resultados do estudo empírico do Trabalho de Conclusão de Curso
"O *mutation score* prediz a eficácia de suítes de teste geradas por LLMs? Um
estudo com submissões reais de exercícios em Python" (Engenharia de Computação,
Centro Universitário INTA -- UNINTA, 2026).

O pipeline gera suítes de teste em pytest com modelos de linguagem de dois
provedores (Claude e DeepSeek), valida-as contra a solução de referência, mede
cobertura e *mutation score* (mutmut) e executa cada suíte contra submissões
reais de estudantes, corretas e incorretas, para medir a taxa de detecção de
defeitos reais e a taxa de falso alarme. Por fim, analisa a correlação de
Spearman, simples e parcial, entre *mutation score* e detecção.

Estudo completo: 4 exercícios do Refactory (1, 3, 4 e 5) x 2 modelos x 10
execuções = 80 suítes, avaliadas sobre 2.367 submissões distintas.

## Conteúdo

    scripts/                 pipeline (00 a 06) e utilitários
    prompts/prompt_v1.txt    prompt enviado aos modelos
    corpus/<exercicio>/      enunciado, referência, testes oficiais, domínio e submissões
    suites_geradas/          código extraído de cada resposta (sem correção manual)
    respostas_brutas/        resposta completa de cada chamada à API (modelo, parâmetros, data)
    resultados/              CSVs de cada etapa e resumo.md
    arquivo/                 execuções preliminares (não fazem parte dos resultados)
    requirements.txt         versões exatas usadas

## Instalação

    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    source .venv/bin/activate   # os scripts chamam python/mutmut pelo PATH

Só a geração de suítes (`01_gerar_suites.py`) usa as APIs. Para ela, copie
`.env.example` para `.env` e preencha `ANTHROPIC_API_KEY` e `DEEPSEEK_API_KEY`.
As suítes e as respostas brutas já estão no repositório, então as demais
etapas podem ser reproduzidas sem chamar nenhuma API.

## Execução

    cd scripts
    python 00_preparar_corpus.py              # rótulo pelos testes oficiais
    python 00b_rotular_diferencial.py         # rótulo por teste diferencial (usado no estudo)
    python 00c_contar_mutantes_referencia.py  # mutantes da referência (efeito teto?)
    python 01_gerar_suites.py --execucoes 10 --simular  # conta chamadas, sem custo
    python 01_gerar_suites.py --execucoes 10  # chama as APIs (custa dinheiro)
    python 02_validar_suites.py               # QP1: validade, tamanho, cobertura
    python 03_rodar_mutmut.py                 # QP2: mutation score
    python 04_rodar_contra_submissoes.py      # QP3 e QP4: detecção e falso alarme
    python 05_analisar.py                     # QP5: correlação simples e parcial
    python 06_modifica_entrada.py             # análise qualitativa: a submissão altera a lista recebida?

O 04 roda 6 pares (submissão, suíte) em paralelo; as 80 suítes levaram cerca de
1h30. Cada script grava um CSV em `resultados/` e não depende do estado em
memória dos anteriores.

## Segurança

Submissões de estudantes e suítes geradas por LLM são código não confiável.
Cada par (submissão, suíte) é executado em subprocesso, num diretório temporário
isolado e com tempo-limite (10 s na etapa 04). Recomenda-se rodar o pipeline em
contêiner ou máquina virtual.

## Conjunto de dados

As submissões vêm do conjunto público do Refactory (Hu et al., ASE 2019,
doi:10.1109/ASE.2019.00044), disponível em
<https://github.com/githubhuyang/refactory>. Os exercícios usados neste estudo
foram convertidos para `corpus/`, com remoção de submissões idênticas. Para
refazer a conversão, baixe o `data.zip` do repositório do Refactory para
`dados-externos/refactory/data.zip` e rode (o conversor lê o zip, não executa
código):

    python -I scripts/converter_refactory.py dados-externos/refactory/data.zip 5 top_k_refactory --deduplicar

Se usar os dados, cite o artigo do Refactory, como pedem os seus autores.

## Adicionar um exercício

Crie `corpus/<nome>/` com:

    enunciado.md
    referencia.py
    testes_oficiais.py        # oráculo do docente
    dominio.py                # entradas do teste diferencial
    submissoes/*.py           # submissões reais, anonimizadas

O pipeline percorre todos os exercícios automaticamente.
`PIPELINE_RAIZ=<dir>` roda os scripts sobre outro diretório com o mesmo layout.

## Observações técnicas

- O código sob teste fica em `codigo/alvo.py`: o mutmut 3.x rejeita pacote chamado `src/`.
- Execução com tempo esgotado conta como reprovada e é registrada.
- Modelos: `claude-opus-5-5` e `deepseek-chat` (a API devolve `deepseek-flash`); temperatura padrão de cada API; nenhuma das APIs permite fixar semente.
