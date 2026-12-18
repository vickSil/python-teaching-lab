# Python Teaching Lab
**Trilha de quatro encontros síncronos para ensinar Python do zero à análise de dados.**

## Contexto
Material de demonstração para mentoria educacional: cada encontro combina explicação, prática, exercício e feedback.

| Aula | Tema | Atividade | Evidência de aprendizagem |
|---|---|---|---|
| 1 | Tipos e condições | Classificador de notas | Valida entrada e explica condições |
| 2 | Coleções e laços | Contagem de frequências | Usa dicionário e laço |
| 3 | Funções e exceções | Média validada | Trata casos extremos |
| 4 | Pandas e análise | Resumo por turma | Interpreta agrupamentos |

## Plano de 120 minutos por encontro
- 10 min: diagnóstico e retomada.
- 25 min: explicação e exemplo.
- 30 min: programação ao vivo e perguntas.
- 35 min: desafio individual ou em dupla.
- 15 min: devolutiva e revisão.
- 5 min: ticket de saída.

## Material
Notebooks 01 a 04 com exercícios e soluções, módulo de exemplos, testes e exemplo de gráfico. O script gera o relatório de uma turma fictícia.

![Exemplo de visualização](outputs/medias.png)

## Rubrica proposta (0–2 pontos em cada critério)
| Critério | 0 | 1 | 2 |
|---|---|---|---|
| Lógica | Não resolve | Resolve parcialmente | Resolve corretamente |
| Código | Não executa | Executa com falhas | Organizado e executável |
| Testes | Não testa | Testa caso comum | Testa casos extremos |
| Comunicação | Não explica | Explica parte | Justifica decisões |

## Resultado e limites
Quatro notebooks de aula, 8 horas planejadas, exemplos e testes. Material não aplicado a uma turma; não há alegação de feedback ou ganho de aprendizagem.

## Público-alvo e pré-requisitos
Pessoas iniciantes em programação, com conhecimentos básicos de informática. Não é necessário conhecimento anterior de Python. O encontro pode ser realizado com Jupyter, VS Code ou Google Colab.

## Objetivos de aprendizagem
Ao final do minicurso, espera-se que o participante seja capaz de:
1. Explicar tipos, operadores e estruturas condicionais.
2. Usar listas, dicionários e laços para organizar informações.
3. Decompor problemas em funções, validar entradas e lidar com exceções.
4. Carregar dados CSV, tratar valores ausentes, agrupar dados e visualizar resultados.
5. Comunicar uma conclusão descritiva, reconhecendo os limites dos dados.

## Guia do instrutor

| Encontro | Conceitos | Atividade avaliativa |
|---|---|---|
| 01 | variáveis, tipos, operadores, condicionais | classificar notas com casos de fronteira |
| 02 | listas, dicionários, iteração | contar frequências por tema |
| 03 | funções, validação, exceções | calcular média com tratamento de entradas |
| 04 | CSV, Pandas, agrupamentos, Matplotlib | produzir um relatório simples por turma |

Consulte [o roteiro pedagógico](docs/PLANO_DE_AULAS.md) para a sequência sugerida, perguntas diagnósticas e critérios de avaliação. As soluções estão nos notebooks, em células separadas. Oriente os estudantes a tentar os desafios antes de consultá-las.

## Projeto integrador
Usar um pequeno conjunto fictício de notas para construir um resumo por turma, apresentar um gráfico e explicar quais conclusões podem ou não ser tiradas. Entregáveis: notebook executado, tabela agregada, gráfico e um parágrafo interpretativo. Aplicar a rubrica proposta neste README, com feedback individualizado.

## Arquivos
- `01-fundamentos.ipynb` a `04-dados.ipynb`: conteúdo, prática, exercícios e soluções.
- `docs/PLANO_DE_AULAS.md`: planejamento das quatro aulas.
- `data/notas.csv`: dados demonstrativos da aula final.
- `src/exercises.py`: funções de referência.
- `tests/test_exercises.py`: casos comuns e de exceção.
- `outputs/`: tabela, gráfico e métricas demonstrativas.

## English summary
Four proposed live Python lessons with guided exercises, sample solutions, a formative assessment rubric and code tests.

## Execução local (Python 3.12)
No terminal, dentro da pasta do repositório:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests
```
Os scripts e testes têm integração contínua configurada em `.github/workflows/ci.yml`; o resultado no GitHub só será conhecido após a publicação.

No Linux/macOS, substitua `.\.venv\Scripts\python.exe` por `.venv/bin/python`.
Para executar notebooks localmente, instale também `python -m pip install ipykernel` no ambiente selecionado. Abra `notebook.ipynb` no VS Code (extensão Jupyter), Jupyter ou Colab após disponibilizar os arquivos do repositório no ambiente e instalar as dependências. Execute a partir da raiz do projeto.

## Verificação local

Python 3.12.16: 4 testes automatizados aprovados; script principal executado com sucesso. As células de código dos notebooks também foram verificadas sequencialmente em Python. O workflow de CI será executado após o push ao GitHub.

## Transparência
Base inicial desenvolvida com assistência de IA para estudo e adaptação. Registre suas próprias alterações, experimentos e aprendizados antes de apresentá-la como trabalho pessoal. Não há aplicação em produção nem impacto em usuários comprovado.
