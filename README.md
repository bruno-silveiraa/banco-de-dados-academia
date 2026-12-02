# Projeto - Banco de Dados para Academia

## Integrantes

- Bruno Silveira
- Felipe Lamy Rosa Rennó
- Yuri Guimenti Chiarini de Faria

## Tema

Sistema de Gerenciamento de Academia.

## 1. Descrição do projeto

O projeto consiste no desenvolvimento de um banco de dados relacional para o gerenciamento de uma academia, integrado a uma aplicação desenvolvida em Python.

O sistema permite cadastrar, consultar, atualizar e remover informações sobre alunos, professores, planos, fichas de treino, treinos e exercícios, além de representar os relacionamentos existentes entre essas informações.

O projeto foi desenvolvido em três etapas ao longo da disciplina de Banco de Dados, envolvendo a modelagem, a implementação em SQL e a integração com uma linguagem de programação.

## 2. Objetivos

- Desenvolver um banco de dados relacional aplicado ao contexto de uma academia.
- Garantir a integridade referencial entre as tabelas.
- Realizar operações de cadastro, consulta, atualização e exclusão de registros.
- Implementar consultas com diferentes tipos de relacionamentos.
- Desenvolver regras de negócio utilizando Procedures, Views, Trigger e Functions.
- Integrar o banco de dados MySQL com uma aplicação Python.
- Disponibilizar um menu interativo para o gerenciamento das entidades.

## 3. Tecnologias utilizadas

- MySQL 8.0
- MySQL Workbench
- SQL
- Python
- MySQL Connector/Python
- GitHub

## 4. Primeira entrega - Modelagem do banco de dados

Na primeira etapa, foi desenvolvido o modelo do banco de dados, identificando as entidades, os atributos, as chaves primárias, as chaves estrangeiras e os relacionamentos.

### Entidades

| Entidade | Descrição |
|---|---|
| Plano | Planos oferecidos pela academia. |
| Aluno | Dados cadastrais dos alunos. |
| Ficha_treino | Objetivos e fichas de treino dos alunos. |
| Professor | Professores, especialidades e supervisores. |
| Treino | Treinos elaborados pelos professores. |
| Exercicio | Exercícios e grupos musculares. |
| Treino_exercicio | Associação entre treinos e exercícios, incluindo séries e repetições. |

### Relacionamentos

| Relacionamento | Cardinalidade |
|---|---|
| Aluno e Ficha_treino | 1:1 |
| Plano e Aluno | 1:N |
| Professor e Treino | 1:N |
| Professor e Supervisor | 1:N (recursivo) |
| Treino e Exercicio | N:M |

O modelo desenvolvido está disponível no arquivo `academia.mwb`, que pode ser aberto no MySQL Workbench.

## 5. Segunda entrega - Implementação do banco de dados

Na segunda etapa, foi realizada a implementação do banco de dados utilizando SQL.

Foram desenvolvidos:

- 7 tabelas.
- 6 chaves estrangeiras.
- Comandos DDL, DML e DCL.
- Inserção de registros em todas as tabelas.
- 2 usuários.
- 2 roles de acesso.
- 8 consultas independentes utilizando JOIN.
- 2 Procedures.
- 4 Views.
- 1 Trigger.
- 2 Functions.

### Procedures

- `Cancelar_Matricula`: realiza a exclusão da ficha de treino antes da exclusão do aluno.
- `Promover_Professor`: remove a associação de um professor com seu supervisor.

### Views

- `View_Alunos_Planos`
- `View_Treinos_Professores`
- `View_Alunos_Fichas`
- `View_Exercicios_Treinos`

### Trigger

- `Impedir_Exclusao_Aluno`: impede a exclusão direta de alunos que possuem fichas de treino associadas.

### Functions

- `Contar_Alunos`: retorna a quantidade de alunos cadastrados.
- `Calcular_Valor_Anual_Plano`: calcula o custo anual equivalente dos planos cadastrados.

### Controle de acesso

Foram criadas as roles Professor e Supervisor, com diferentes níveis de permissão de acordo com as responsabilidades de cada funcionário.

O script SQL definitivo está disponível no arquivo [academia.sql](academia.sql).

As justificativas e os detalhes da implementação estão disponíveis na [documentação da segunda entrega](README_SEGUNDA_ENTREGA.md).

## 6. Terceira entrega - Integração Python e MySQL

Na terceira etapa, foi desenvolvida uma aplicação em Python integrada ao banco de dados MySQL.

A comunicação entre a aplicação e o banco de dados é realizada por meio da biblioteca `mysql-connector-python`.

O código foi organizado utilizando classes, menus e o padrão DAO (Data Access Object), separando as operações de acesso ao banco de dados da interação com o usuário.

### Organização da aplicação

| Componente | Finalidade |
|---|---|
| Entrada | Funções auxiliares de entrada de dados. |
| Menu | Menus interativos e interação com o usuário. |
| Tabelas | Classes que representam as entidades. |
| TabelasDAO | Classes responsáveis pelas operações SQL. |
| ConnectionDAO.py | Configuração, abertura e encerramento das conexões. |
| ConsultasDAO.py | Consultas envolvendo os relacionamentos entre tabelas. |
| main.py | Arquivo principal da aplicação. |

### Menu principal

O sistema disponibiliza as seguintes opções:

```text
========== Academia - Python + MySQL ==========
1 - Alunos
2 - Planos
3 - Fichas de treino
4 - Professores
5 - Treinos
6 - Exercicios
7 - Exercicios de um treino
8 - Consultas com JOIN
0 - Sair
===============================================
```

### Operações CRUD

A aplicação disponibiliza operações de gerenciamento para as sete entidades do banco de dados.

- CREATE: inserção de novos registros.
- READ: consulta geral e consulta por filtros.
- UPDATE: atualização de registros.
- DELETE: exclusão de registros mediante filtros.

As operações de exclusão utilizam identificadores ou chaves correspondentes aos registros, evitando exclusões em massa acidentais.

O menu de planos também disponibiliza uma operação de atualização sem filtro, destinada ao reajuste percentual dos valores de todos os planos. Essa operação solicita confirmação do usuário.

### Consultas com JOIN

A aplicação possui um menu específico para consultas envolvendo relacionamentos.

| Tipo | Consulta |
|---|---|
| 1:1 | Alunos e suas fichas de treino. |
| 1:N | Alunos e seus respectivos planos. |
| 1:N | Quantidade de alunos por plano. |
| 1:N | Professores e seus respectivos treinos. |
| 1:N | Professores e seus supervisores. |
| N:M | Exercícios associados aos treinos, com séries e repetições. |

Foram utilizados INNER JOIN, LEFT JOIN, SELF JOIN, GROUP BY e funções de agregação.

A aplicação também permite acessar funcionalidades implementadas diretamente no banco de dados, como Procedures e Functions.

## 7. Estrutura do repositório

```text
banco-de-dados-academia/
|
|-- academia.mwb
|-- academia.sql
|-- 02_Entrega_Academia_FINAL.sql
|-- README.md
|-- README_SEGUNDA_ENTREGA.md
|
|-- Integracao_academia/
    |-- Entrada/
    |-- Menu/
    |-- Tabelas/
    |-- TabelasDAO/
    |-- main.py
    |-- requirements.txt
```

O arquivo `02_Entrega_Academia_FINAL.sql` foi mantido como registro da segunda entrega original.

Para instalar a versão atualizada do banco de dados, deve ser utilizado o arquivo `academia.sql`.

## 8. Instruções para instalação e execução

### Pré-requisitos

- MySQL Server 8.0.
- MySQL Workbench.
- Python 3.12 ou versão compatível.
- Biblioteca mysql-connector-python.

### Etapa 1 - Configuração do banco de dados

1. Abrir o MySQL Workbench.
2. Conectar ao servidor MySQL.
3. Abrir o arquivo `academia.sql`.
4. Executar o script completo com um usuário que possua permissões administrativas.

**Atenção:** o script recria o banco de dados academia. Caso exista um banco com informações importantes, realize um backup antes da execução.

### Etapa 2 - Configuração da aplicação Python

Baixar os arquivos do repositório e abrir a pasta `Integracao_academia` em um editor de código, como o Visual Studio Code.

Abrir o terminal nessa pasta e criar um ambiente virtual:

```powershell
python -m venv .venv
```

Ativar o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar a biblioteca de conexão:

```powershell
python -m pip install -r requirements.txt
```

Alternativamente, a biblioteca pode ser instalada diretamente:

```powershell
python -m pip install mysql-connector-python
```

### Etapa 3 - Configuração da conexão

Abrir o arquivo `TabelasDAO/ConnectionDAO.py` e configurar os dados de acesso ao servidor MySQL.

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "SUA_SENHA_MYSQL",
    "database": "academia"
}
```

Substituir `SUA_SENHA_MYSQL` pela senha configurada no servidor local.

### Etapa 4 - Executar a aplicação

No terminal, executar:

```powershell
python main.py
```

Após a execução, será apresentado o menu principal do sistema.

## 9. Testes e validação

Durante o desenvolvimento da integração, foram realizados testes práticos das seguintes funcionalidades:

- Conexão entre Python e MySQL.
- Inicialização do menu principal.
- Consulta geral de alunos.
- Busca de alunos por nome.
- Cadastro de aluno.
- Atualização cadastral de aluno.
- Exclusão de aluno utilizando filtro por ID.
- Contagem de alunos utilizando Function.
- Busca de planos por nome.
- Execução da operação de reajuste geral dos planos com percentual de 0%.
- Consultas com JOIN dos tipos 1:1, 1:N e N:M.

O teste de cadastro, atualização e exclusão foi realizado utilizando um aluno fictício, preservando os registros originais.

As demais funcionalidades foram revisadas no código-fonte.

## 10. Apresentação final

A apresentação final demonstra a estrutura do banco de dados, o código desenvolvido em Python, a configuração da conexão e o funcionamento da integração entre a aplicação e o MySQL.

O link do vídeo será disponibilizado após a conclusão da gravação.

## 11. Conclusão

O desenvolvimento do projeto possibilitou a aplicação prática dos conceitos estudados na disciplina de Banco de Dados, desde a modelagem até a integração com uma linguagem de programação.

A utilização do MySQL em conjunto com Python permitiu desenvolver uma aplicação interativa para o gerenciamento de uma academia, aplicando operações CRUD, consultas relacionais, controle de acesso e regras de negócio.

O projeto reúne as três etapas desenvolvidas ao longo do semestre em um único repositório.
