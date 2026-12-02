# Projeto Banco de Dados – Academia | Segunda Entrega

## 1. Introdução

O projeto consiste no desenvolvimento de um banco de dados relacional para o gerenciamento de uma academia, permitindo o controle de alunos, planos, professores, fichas de treino, treinos e exercícios.

Nesta segunda entrega, foi realizada a implementação do modelo relacional no MySQL, incluindo a criação das tabelas, inserção e manipulação de dados, consultas com JOIN, controle de acesso e implementação de Procedures, Views, Trigger e Functions.

O arquivo atualizado e definitivo desta etapa é o `academia.sql`.

## 2. DDL – Estrutura do banco de dados

O banco de dados é composto por sete tabelas:

| Tabela | Finalidade |
|---|---|
| Plano | Armazenar os planos oferecidos pela academia, seus valores e duração. |
| Aluno | Armazenar os dados cadastrais dos alunos e seus respectivos planos. |
| Ficha_treino | Registrar os objetivos e a data de criação da ficha de cada aluno. |
| Professor | Armazenar os professores, suas especialidades e supervisores. |
| Treino | Registrar os treinos elaborados pelos professores. |
| Exercicio | Armazenar os exercícios disponíveis e seus grupos musculares. |
| Treino_exercicio | Associar os exercícios aos treinos, informando séries e repetições. |

Foram utilizadas chaves primárias e seis chaves estrangeiras para estabelecer os relacionamentos e garantir a integridade referencial.

A tabela Ficha_treino possui uma restrição UNIQUE no identificador do aluno, impedindo que um mesmo aluno possua mais de uma ficha.

A tabela Treino_exercicio possui uma chave primária composta pelos identificadores do treino e do exercício, evitando a duplicação de uma mesma associação.

## 3. Inserção de dados

Foram inseridos registros representativos do funcionamento de uma academia, permitindo demonstrar os relacionamentos e testar as operações implementadas.

Ao final da execução do script, são esperadas as seguintes quantidades:

| Tabela | Registros |
|---|---:|
| Plano | 5 |
| Aluno | 5 |
| Ficha_treino | 5 |
| Professor | 5 |
| Treino | 8 |
| Exercicio | 12 |
| Treino_exercicio | 5 |
| Total | 45 |

## 4. DML – Manipulação de dados

Foram utilizados comandos INSERT, UPDATE e DELETE para representar situações comuns no gerenciamento da academia.

### UPDATE – Atualização do telefone

Foi atualizado o telefone do aluno Felipe Silva, identificado pelo ID 5.

Justificativa: alunos podem alterar seus dados de contato durante o período de matrícula. A utilização do WHERE garante que somente o cadastro desejado seja modificado.

### UPDATE – Alteração de exercício

O exercício de ID 8, anteriormente cadastrado como Rosca Materlo, foi alterado para Rosca Concentrada.

Justificativa: permitir a manutenção e substituição de informações cadastradas no catálogo de exercícios.

### DELETE – Remoção de associação incorreta

Foi removida a associação entre o Treino A, de ID 1, e o exercício Puxada Frontal, de ID 3.

Justificativa: o treino possui como objetivo trabalhar peito e tríceps, enquanto o exercício removido pertence ao grupo muscular das costas.

### INSERT – Inclusão de exercício no treino

Foi inserido o exercício Triceps pulley no Treino A, com três séries e doze repetições.

Justificativa: substituir a associação incorreta por um exercício compatível com a finalidade do treino.

### INSERT – Matrícula de aluno

Foi cadastrado um novo aluno, Lucas Andrade, juntamente com sua ficha de treino.

Justificativa: representar o processo de matrícula de um aluno e disponibilizar registros para demonstrar posteriormente a Procedure de cancelamento de matrícula.

## 5. DCL – Usuários e controle de acesso

Foram criadas duas roles para organizar as permissões de acesso ao banco de dados de acordo com as responsabilidades dos funcionários.

### Role Professor

Possui permissões SELECT, INSERT e UPDATE nas tabelas Treino, Exercicio e Treino_exercicio.

Justificativa: o professor necessita consultar, cadastrar e atualizar treinos e exercícios, mas não precisa possuir acesso administrativo a todo o banco de dados.

### Role Supervisor

Possui permissões SELECT, INSERT, UPDATE, DELETE e EXECUTE no banco de dados academia.

Justificativa: o supervisor possui responsabilidades administrativas mais amplas, incluindo manutenção de registros e execução de procedimentos armazenados.

### Usuários

| Usuário | Role |
|---|---|
| rodrigo | Supervisor |
| carlos | Professor |

Os usuários são criados utilizando CREATE USER e recebem suas respectivas roles por meio do comando GRANT.

O comando SET DEFAULT ROLE permite que as permissões sejam ativadas automaticamente durante o login.

O comando SHOW GRANTS foi incluído para possibilitar a conferência das permissões atribuídas.

A utilização de roles facilita a administração dos acessos e evita a necessidade de configurar individualmente todas as permissões de cada novo funcionário.

## 6. Consultas com JOIN

Foram desenvolvidas consultas independentes para demonstrar os diferentes relacionamentos existentes no banco de dados.

### Relacionamento 1:1 – Aluno e Ficha_treino

O INNER JOIN permite consultar os alunos que possuem ficha de treino, apresentando seus objetivos e datas de criação.

Também foi utilizado LEFT JOIN para identificar alunos que ainda não possuem ficha cadastrada.

Justificativa: facilitar o acompanhamento individual dos alunos e identificar aqueles que precisam receber uma ficha de treino.

### Relacionamento 1:N – Plano e Aluno

Um plano pode estar associado a vários alunos, enquanto cada aluno está associado a um plano.

Foram utilizados INNER JOIN, LEFT JOIN, COUNT e GROUP BY para consultar os planos contratados e contabilizar a quantidade de alunos em cada modalidade.

Justificativa: auxiliar no acompanhamento da distribuição das matrículas entre os planos oferecidos.

### Relacionamento 1:N – Professor e Treino

Um professor pode elaborar vários treinos.

Justificativa: identificar os responsáveis pela elaboração dos treinos e facilitar a organização das atividades dos professores.

### Autorrelacionamento 1:N – Professor e Supervisor

Foi utilizado um SELF JOIN na tabela Professor para identificar o supervisor de cada professor.

Justificativa: representar a hierarquia de supervisão existente na academia.

### Relacionamento N:M – Treino e Exercicio

Um treino pode conter vários exercícios, e um exercício pode participar de vários treinos.

Esse relacionamento é implementado por meio da tabela intermediária Treino_exercicio.

As consultas apresentam os exercícios de cada treino, seus grupos musculares, séries e repetições. Também permitem identificar exercícios que ainda não estão associados a nenhum treino.

Justificativa: facilitar a montagem, consulta e organização dos treinos.

## 7. Procedures

### Cancelar_Matricula

Recebe como parâmetro o identificador do aluno e realiza a exclusão de sua ficha de treino antes de excluir seu cadastro.

Justificativa: centralizar o processo de cancelamento de matrícula, respeitando a ordem de exclusão exigida pelas chaves estrangeiras e pelo Trigger.

### Promover_Professor

Recebe o identificador de um professor e altera seu campo idSupervisor para NULL.

Justificativa: representar a regra de negócio em que um professor promovido à função de supervisor deixa de estar subordinado a outro professor.

A operação também permite centralizar essa alteração em um procedimento específico.

## 8. Views

Foram criadas quatro Views para simplificar consultas recorrentes.

### View_Alunos_Planos

Apresenta os alunos, seus respectivos planos e valores.

Justificativa: facilitar consultas realizadas pela recepção relacionadas às matrículas e mensalidades.

### View_Treinos_Professores

Apresenta os treinos, seus responsáveis e respectivas especialidades.

Justificativa: auxiliar na organização e distribuição das atividades entre os professores.

### View_Alunos_Fichas

Apresenta os alunos, suas fichas de treino, objetivos e datas de criação.

Justificativa: permitir que os professores consultem rapidamente os objetivos dos alunos, sem precisar escrever novamente os comandos JOIN.

### View_Exercicios_Treinos

Apresenta os exercícios associados aos treinos, grupos musculares, séries e repetições.

Justificativa: disponibilizar uma representação organizada dos exercícios que compõem cada treino.

## 9. Trigger

### Impedir_Exclusao_Aluno

Foi criado um Trigger do tipo BEFORE DELETE na tabela Aluno.

Antes da exclusão de um aluno, o Trigger verifica se existe uma ficha de treino associada ao seu cadastro.

Caso exista, a operação é interrompida com uma mensagem personalizada por meio do comando SIGNAL SQLSTATE.

Justificativa: preservar a integridade dos dados e impedir a exclusão direta de alunos que ainda possuem fichas de treino.

A exclusão nesses casos deve respeitar a sequência implementada na Procedure Cancelar_Matricula.

## 10. Functions

### Contar_Alunos

Retorna a quantidade total de alunos cadastrados no banco de dados.

Justificativa: disponibilizar um indicador que pode ser utilizado em consultas e relatórios administrativos da academia.

### Calcular_Valor_Anual_Plano

Recebe o identificador e o valor de um plano, calculando seu custo equivalente para um período de doze meses.

O cálculo considera a periodicidade dos cinco planos cadastrados no projeto.

Justificativa: permitir a comparação financeira entre planos com diferentes durações.

## 11. Verificação do banco de dados

O script SQL inclui consultas para verificar os registros de todas as tabelas, consultar as Views e conferir as permissões dos usuários.

Também foram incluídos exemplos de execução das Functions e da Procedure de cancelamento de matrícula.

O teste do Trigger está disponibilizado como comentário no script, podendo ser executado separadamente para verificar o bloqueio de uma exclusão indevida.

## 12. Instruções de execução

1. Abrir o MySQL Workbench.
2. Conectar ao servidor MySQL 8.0 com um usuário que possua permissões administrativas.
3. Abrir o arquivo academia.sql.
4. Executar o script completo em uma instalação destinada ao projeto.
5. Conferir os resultados das consultas de verificação.

**Atenção:** o script contém o comando DROP DATABASE IF EXISTS academia, que remove o banco de dados anterior antes de recriá-lo. Caso existam informações importantes, deve ser realizado um backup antes da execução.

## 13. Conclusão

A segunda entrega consolidou a implementação do banco de dados da academia, aplicando os conceitos estudados na disciplina de Banco de Dados.

A estrutura desenvolvida permite o gerenciamento dos registros, a realização de consultas relacionais, o controle de permissões e a implementação de regras de negócio diretamente no MySQL.

Esse banco de dados também serve como base para a terceira entrega, na qual foi realizada a integração com uma aplicação desenvolvida em Python.
