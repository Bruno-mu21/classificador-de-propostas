# 🤖 Classificador Inteligente de Propostas

> Extração de dados com IA generativa e classificação automatizada de propostas de fornecedores com Python.

## 📌 Sobre o projeto

Este projeto foi desenvolvido como solução para um desafio técnico de estágio. Seu objetivo é transformar propostas apresentadas em linguagem natural em dados estruturados e aplicar critérios objetivos de seleção, permitindo comparar fornecedores de forma consistente, transparente e reproduzível.

A solução combina uma etapa de extração de informações com o ChatGPT e uma etapa de validação, classificação e ordenação implementada em Python. A execução do classificador não depende de acesso à internet, de uma API de IA ou de bibliotecas externas.

## 🚀 Tecnologias e conceitos

| Tecnologia ou conceito | Aplicação |
|---|---|
| Python 3 | Lógica de classificação e validação |
| JSON | Representação estruturada das propostas |
| ChatGPT | Apoio à extração de informações dos textos |
| Engenharia de prompts | Definição das regras de extração e do formato de saída |
| `json` e `pathlib` | Leitura de arquivos com a biblioteca padrão do Python |
| Git e GitHub | Versionamento e documentação |

## ⚙️ Como funciona

```mermaid
flowchart TD
    A[Textos das propostas] --> B[Extração com IA generativa]
    B --> C[Dados estruturados em JSON]
    C --> D[Validação em Python]
    D --> E{Atende aos critérios?}
    E -->|Sim| F[Ordenação das aprovadas]
    E -->|Não| G[Registro dos motivos da reprovação]
    F --> H[Relatório no terminal]
    G --> H
```

### 1. Extração e estruturação

O processo de extração considera os identificadores das propostas, os custos em reais, os prazos de entrega em dias úteis e o número de pessoas. Também registra o trecho de origem de cada informação no campo `fontes`, favorecendo a rastreabilidade.

Informações ausentes são representadas por `null`. O valor zero é aceito como um dado válido e não é confundido com uma informação ausente.

### 2. Validação e classificação

Para ser classificada, a proposta deve apresentar todos os campos exigidos e respeitar os limites definidos no desafio:

- Custo de até R$ 3.000.
- Prazo de entrega de até cinco dias úteis.
- Número de pessoas informado.

As propostas aprovadas são ordenadas pelos seguintes critérios, nesta ordem:

1. Maior número de pessoas.
2. Menor custo.
3. Identificador da proposta, em ordem crescente, como desempate.

As propostas não classificadas são exibidas com os respectivos motivos, sem serem descartadas silenciosamente.

## 📂 Estrutura do projeto

```text
classificador-de-propostas/
├── classificar.py    # Validação, classificação e relatório
├── propostas.json   # Dados estruturados e fontes de origem
├── registro.txt     # Registro do processo de extração e dos prompts
└── README.md        # Documentação do projeto
```

## 💻 Como executar

### Pré-requisitos

- Python 3 instalado.

Abra um terminal na pasta do projeto e execute:

```bash
python classificar.py
```

Se o comando `python` não estiver disponível, tente `python3` ou, no Windows com o Python Launcher instalado, `py -3`.

O programa carrega automaticamente o arquivo `propostas.json` localizado ao lado do script e exibe o resultado no terminal. Não é necessário instalar dependências com `pip`.

## 📊 Resultado do teste

Com os sete registros fornecidos no arquivo de entrada original, a execução foi concluída com sucesso:

| Resultado | Quantidade |
|---|---:|
| Propostas analisadas | 7 |
| Propostas classificadas | 4 |
| Propostas não classificadas | 3 |

A classificação é determinística para o mesmo conjunto de dados e as mesmas regras. A qualidade da extração inicial, realizada com apoio de IA, deve ser conferida com os textos de origem.

## 🧠 Conhecimentos aplicados

- Inteligência artificial generativa e engenharia de prompts.
- Extração e estruturação de dados.
- Automação de processos e regras de negócio.
- Validação de dados e tratamento de informações ausentes.
- Ordenação multicritério e apoio à tomada de decisão.
- Rastreabilidade das informações.
- Programação em Python e organização de projetos.

## 🔭 Melhorias futuras

- [ ] Implementar testes automatizados.
- [ ] Validar o esquema dos arquivos JSON antes do processamento.
- [ ] Permitir a configuração dos critérios sem editar o código.
- [ ] Exportar relatórios em CSV.
- [ ] Criar uma interface visual para análise das propostas.
- [ ] Integrar a extração automatizada de documentos, com validação humana dos resultados.

## 📋 Contexto e limitações

O projeto demonstra uma solução de apoio à avaliação de propostas. O uso de IA ocorreu na etapa de extração e a classificação foi implementada em Python, com regras explícitas. Não se trata de um modelo de IA treinado nem de um sistema que realiza automaticamente contratações ou decisões comerciais.

Por se tratar de um desafio de estágio, os materiais originais e os dados fornecidos devem ser compartilhados publicamente somente com autorização. Caso necessário, utilize dados fictícios para uma demonstração pública.

## 👨‍💻 Autor

**Bruno Musser** — Estudante de Engenharia da Computação, com interesse em Inteligência Artificial, automação, análise de dados e desenvolvimento de soluções tecnológicas.

[GitHub](https://github.com/Bruno-mu21)
