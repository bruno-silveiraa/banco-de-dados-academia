-- SEGUNDA ENTREGA - PROJETO BANCO DE DADOS ACADEMIA (versao corrigida)
-- MySQL 8.0 | Script para instalacao em um banco NOVO / VAZIO.
-- Os INSERTs nao sao idempotentes e podem duplicar dados.
DROP DATABASE IF EXISTS academia;
CREATE DATABASE IF NOT EXISTS academia;
USE academia;

-- 1. DDL - ESTRUTURA
CREATE TABLE IF NOT EXISTS Plano(
    idPlano INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(45) NOT NULL,
    valor DECIMAL(10,2) NOT NULL CHECK (valor > 0),
    duracao VARCHAR(45),
    planocol INT NOT NULL
);

CREATE TABLE IF NOT EXISTS Aluno(
    idAluno INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14),
    dataNascimento DATE NOT NULL,
    telefone VARCHAR(15),
    idPlano INT NOT NULL,
    FOREIGN KEY (idPlano) REFERENCES Plano(idPlano)
);

CREATE TABLE IF NOT EXISTS Ficha_treino(
    idFicha INT AUTO_INCREMENT PRIMARY KEY,
    dataCriacao DATE NOT NULL,
    objetivo VARCHAR(100),
    idAluno INT NOT NULL UNIQUE,
    FOREIGN KEY (idAluno) REFERENCES Aluno(idAluno)
);

CREATE TABLE IF NOT EXISTS Professor(
    idProfessor INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL,
    especialidade VARCHAR(45) NOT NULL,
    idSupervisor INT,
    FOREIGN KEY (idSupervisor) REFERENCES Professor(idProfessor)
);

CREATE TABLE IF NOT EXISTS Treino(
    idTreino INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(45),
    descricao VARCHAR(100),
    idProfessor INT NOT NULL,
    FOREIGN KEY (idProfessor) REFERENCES Professor(idProfessor)
);

CREATE TABLE IF NOT EXISTS Exercicio(
    idExercicio INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(45) NOT NULL,
    grupoMuscular VARCHAR(45) NOT NULL
);

CREATE TABLE IF NOT EXISTS Treino_exercicio(
    idTreino INT,
    idExercicio INT,
    series INT,
    repeticoes INT,
    PRIMARY KEY (idTreino, idExercicio),
    FOREIGN KEY (idTreino) REFERENCES Treino(idTreino),
    FOREIGN KEY (idExercicio) REFERENCES Exercicio(idExercicio)
);

-- 2. INSERTS 
-- PLANO
INSERT INTO Plano (nome, valor, duracao, planocol) VALUES ('Mensal', 99.90, '1 mes', 1);
INSERT INTO Plano (nome, valor, duracao, planocol) VALUES ('Anual', 850.00, '1 ano', 2);
INSERT INTO Plano (nome, valor, duracao, planocol) VALUES ('Bimestral', 180.00, '2 meses', 3);
INSERT INTO Plano (nome, valor, duracao, planocol) VALUES ('Trimestral', 280.00, '3 meses', 4);
INSERT INTO Plano (nome, valor, duracao, planocol) VALUES ('Semestral', 5000.00, '6 meses', 5);

-- ALUNO
INSERT INTO Aluno (idAluno, nome, cpf, dataNascimento, telefone, idPlano) VALUES (1, 'Felipe Loschi', '123.456.789-00', '2004-05-15', '(35) 99999-1234', 1);
INSERT INTO Aluno (idAluno, nome, cpf, dataNascimento, telefone, idPlano) VALUES (3, 'Pedro Henrique', '127.466.719-80', '2003-10-15', '(35) 97899-1534', 3);
INSERT INTO Aluno (idAluno, nome, cpf, dataNascimento, telefone, idPlano) VALUES (4, 'Felipe Souza', '123.456.789-00', '2005-08-15', '(35) 99569-1434', 1);
INSERT INTO Aluno (idAluno, nome, cpf, dataNascimento, telefone, idPlano) VALUES (5, 'Felipe Silva', '745.840.381-27', '2006-12-15', '(35) 99729-1734', 5);
INSERT INTO Aluno (idAluno, nome, cpf, dataNascimento, telefone, idPlano) VALUES (6, 'João Pedro', '123.456.789-00', '2001-05-09', '(35) 98745-2459', 4);

-- FICHA TREINO
INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES ('2026-11-10', 'Hipertrofia', 1);
INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES ('2022-08-15', 'Ganho de Forca', 3);
INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES ('2023-05-18', 'Hipertrofia', 4);
INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES ('2022-01-10', 'Reabilitacao', 5);
INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES ('2026-11-12', 'Condicionamento Fisico', 6);

-- PROFESSOR
INSERT INTO Professor (nome, cpf, especialidade, idSupervisor) VALUES ('Rodrigo Silva', '987.654.321-00', 'Musculacao', NULL);
INSERT INTO Professor (nome, cpf, especialidade, idSupervisor) VALUES ('Carlos Simao', '917.624.331-80', 'Emagrecimento', 1);
INSERT INTO Professor (nome, cpf, especialidade, idSupervisor) VALUES ('Mendonca Lima', '787.614.371-70', 'Ganho de Forca', 1);
INSERT INTO Professor (nome, cpf, especialidade, idSupervisor) VALUES ('Eduardo Ruiz', '887.684.322-10', 'Hipertrofia', 1);
INSERT INTO Professor (nome, cpf, especialidade, idSupervisor) VALUES ('Pablo Emilio', '977.654.330-20', 'Reabilitacao', 1);

-- TREINO
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino A', 'Peito e Triceps', 1);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino B', 'Costas e Triceps', 1);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino C', 'Cardio', 1);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino D', 'Pernas', 1);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino A', 'Peito e Triceps', 2);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino B', 'Costas e Triceps', 3);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino A', 'Peito e Triceps', 4);
INSERT INTO Treino (nome, descricao, idProfessor) VALUES ('Treino D', 'Pernas', 5);

-- EXERCICIO
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Supino reto', 'Peito');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Supino Inclinado', 'Peito');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Puxada Frontal', 'Costas');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Remada Baixa', 'Costas');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Agachamento Livre', 'Pernas');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Leg Press', 'Pernas');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Rosca Direta', 'Biceps');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Rosca Materlo', 'Biceps');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Triceps pulley', 'Triceps');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Triceps testa', 'Triceps');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Esteira', 'Cardio');
INSERT INTO Exercicio (nome, grupoMuscular) VALUES ('Bicicleta', 'Cardio');

-- TREINO_EXERCICIO
INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) VALUES (1, 1, 4, 12);
INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) VALUES (1, 3, 3, 15);
INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) VALUES (4, 5, 3, 15);
INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) VALUES (3, 11, 1, 100);
INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) VALUES (2, 4, 3, 12);

-- 3. DML(INSERT, UPDATE e DELETE da segunda entrega)

-- [UPDATE 1] Atualizacao cadastral.
-- Justificativa: o aluno 5 trocou de numero de celular.
UPDATE Aluno SET telefone = '(35) 99569-7239' WHERE idAluno = 5;

-- [UPDATE 2] Correcao de dado.
-- Justificativa: o exercicio 8 foi cadastrado com erro de digitacao
-- ('Rosca Materlo'). 
UPDATE Exercicio SET nome = 'Rosca Concentrada' WHERE idExercicio = 8;

-- [DELETE] Remocao de exercicio cadastrado no treino errado.
-- Justificativa: o Treino 1 e 'Peito e Triceps', mas tinha 'Puxada Frontal'.
DELETE FROM Treino_exercicio WHERE idTreino = 1 AND idExercicio = 3;

-- [INSERT] Exercicio correto no lugar do removido.
-- Justificativa: o Treino 1 ficou sem exercicio de triceps; adiciona-se
-- 'Triceps pulley' (id 9), de acordo com a descricao do treino.
INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) VALUES (1, 9, 3, 12);

-- [INSERT] Matricula de um novo aluno com ficha de treino.
-- Justificativa: registra a entrada do aluno 2, que sera usado na secao 5
-- para demonstrar o cancelamento de matricula pela procedure.
INSERT INTO Aluno (idAluno, nome, cpf, dataNascimento, telefone, idPlano) VALUES (2, 'Lucas Andrade', '321.654.987-11', '2002-03-20', '(35) 98888-4321', 2);
INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES ('2026-11-20', 'Emagrecimento', 2);

-- 4. VIEWS
-- View_Alunos_Planos
-- Justificativa: a recepcao consulta com frequencia qual plano cada aluno
-- tem e quanto paga.
CREATE OR REPLACE VIEW View_Alunos_Planos AS
SELECT a.idAluno, a.nome AS nome_aluno, p.nome AS nome_plano, p.valor AS valor_plano
FROM Aluno a INNER JOIN Plano p ON a.idPlano = p.idPlano;

-- View_Treinos_Professores
-- Justificativa: permite ver rapidamente quais treinos cada professor
-- montou e a especialidade dele, util para distribuir alunos entre
-- os professores.
CREATE OR REPLACE VIEW View_Treinos_Professores AS
SELECT t.idTreino, t.nome AS nome_treino, t.descricao AS descricao_treino,
       p.nome AS nome_professor, p.especialidade
FROM Treino t INNER JOIN Professor p ON t.idProfessor = p.idProfessor;

-- View_Alunos_Fichas
-- Justificativa: junta aluno e ficha para o professor ver o
-- objetivo de cada aluno sem precisar escrever o JOIN toda vez.
CREATE OR REPLACE VIEW View_Alunos_Fichas AS
SELECT a.idAluno, a.nome AS nome_aluno, f.idFicha, f.dataCriacao, f.objetivo
FROM Aluno a INNER JOIN Ficha_treino f ON a.idAluno = f.idAluno;

-- View_Exercicios_Treinos
-- Justificativa: a tabela Treino_exercicio guarda so ids. A view monta o
-- treino "legivel" (nome do exercicio, grupo muscular, series e
-- repeticoes), que e o que o aluno recebe impresso.
CREATE OR REPLACE VIEW View_Exercicios_Treinos AS
SELECT t.idTreino, t.nome AS nome_treino, e.nome AS nome_exercicio,
       e.grupoMuscular, te.series, te.repeticoes
FROM Treino_exercicio te
INNER JOIN Treino t ON te.idTreino = t.idTreino
INNER JOIN Exercicio e ON te.idExercicio = e.idExercicio;

DELIMITER $$

-- 5. PROCEDURES

-- Cancelar_Matricula
-- Justificativa: cancelar uma matricula exige apagar a ficha ANTES do
-- aluno (por causa da FK e do trigger da secao 7). Centralizar isso numa
-- procedure garante que a ordem correta seja sempre seguida, em vez de
-- depender de quem executa lembrar os dois DELETEs.
CREATE PROCEDURE Cancelar_Matricula(IN p_idAluno INT)
BEGIN
    DELETE FROM Ficha_treino WHERE idAluno = p_idAluno;
    DELETE FROM Aluno WHERE idAluno = p_idAluno;
END $$

-- Promover_Professor
-- Justificativa: quando um professor vira supervisor ele deixa de ter
-- supervisor. A procedure da um nome claro a essa regra de negocio e
-- pode ser liberada (EXECUTE) sem dar UPDATE livre na tabela Professor.
CREATE PROCEDURE Promover_Professor(IN p_idProfessor INT)
BEGIN
    UPDATE Professor SET idSupervisor = NULL WHERE idProfessor = p_idProfessor;
END $$

-- 6. FUNCTIONS

-- Contar_Alunos
-- Justificativa: o total de alunos ativos e um indicador usado em
-- relatorios. A function retorna um unico valor e pode ser usada dentro
-- de qualquer SELECT.
CREATE FUNCTION Contar_Alunos()
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE total INT;
    SELECT COUNT(*) INTO total FROM Aluno;
    RETURN total;
END $$

-- Calcular_Valor_Anual_Plano
-- Justificativa: os planos tem duracoes diferentes, entao comparar so o
-- campo valor engana (R$ 99,90 mensal x R$ 850,00 anual). A function
-- converte cada plano para o custo de 12 meses, permitindo comparar.
CREATE FUNCTION Calcular_Valor_Anual_Plano(p_idPlano INT, p_valorPlano DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
BEGIN
    DECLARE total_ano DECIMAL(10,2);
    CASE p_idPlano
        WHEN 1 THEN SET total_ano = p_valorPlano * 12;
        WHEN 2 THEN SET total_ano = p_valorPlano;
        WHEN 3 THEN SET total_ano = p_valorPlano * 6;
        WHEN 4 THEN SET total_ano = p_valorPlano * 4;
        WHEN 5 THEN SET total_ano = p_valorPlano * 2;
        ELSE SET total_ano = NULL;
    END CASE;
    RETURN total_ano;
END $$

-- 7. TRIGGER

-- Impedir_Exclusao_Aluno
-- Justificativa: apagar um aluno direto deixaria a ficha de treino sem
-- dono (ou falharia com erro generico de FK). 
CREATE TRIGGER Impedir_Exclusao_Aluno
BEFORE DELETE ON Aluno
FOR EACH ROW
BEGIN
    IF EXISTS (SELECT 1 FROM Ficha_treino WHERE idAluno = OLD.idAluno) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Nao e permitido excluir aluno com ficha de treino';
    END IF;
END $$

DELIMITER ;

-- Testes da procedure, function e trigger
-- Cancela a matricula do aluno 2 (inserido na secao 3): apaga ficha e aluno.
CALL Cancelar_Matricula(2);
SELECT * FROM Aluno WHERE idAluno = 2;          -- deve retornar vazio

SELECT Contar_Alunos() AS total_alunos;         -- deve retornar 5
SELECT nome, valor, Calcular_Valor_Anual_Plano(idPlano, valor) AS custo_anual FROM Plano;

-- Teste do trigger (descomente para ver o erro esperado):
-- DELETE FROM Aluno WHERE idAluno = 1;
-- Erro esperado: 'Nao e permitido excluir aluno com ficha de treino'

-- 8. USUARIOS E ROLES
-- Justificativa: as permissoes sao dadas a funcoes (roles), nao direto a
-- pessoas. Se entrar um novo professor, basta dar a ele a role, sem
-- repetir cada GRANT.
CREATE ROLE IF NOT EXISTS 'Professor'@'%', 'Supervisor'@'%';

-- Professor: monta treinos, entao so precisa mexer em Treino, Exercicio e
-- Treino_exercicio. Nao tem DELETE nem acesso a dados de alunos/planos.
GRANT SELECT, INSERT, UPDATE ON academia.Treino TO 'Professor'@'%';
GRANT SELECT, INSERT, UPDATE ON academia.Exercicio TO 'Professor'@'%';
GRANT SELECT, INSERT, UPDATE ON academia.Treino_exercicio TO 'Professor'@'%';

-- Supervisor: gerencia a academia inteira, inclusive excluir registros e
-- executar as procedures (cancelar matricula, promover professor).
GRANT SELECT, INSERT, UPDATE, DELETE, EXECUTE ON academia.* TO 'Supervisor'@'%';

-- Usuarios
-- Rodrigo (idProfessor 1) nao tem supervisor - recebe a role Supervisor.
-- Carlos (idProfessor 2) e supervisionado - recebe a role Professor.
CREATE USER IF NOT EXISTS 'rodrigo'@'localhost' IDENTIFIED BY 'Rodrigo@2026';
CREATE USER IF NOT EXISTS 'carlos'@'localhost' IDENTIFIED BY 'Carlos@2026';

GRANT 'Supervisor'@'%' TO 'rodrigo'@'localhost';
GRANT 'Professor'@'%' TO 'carlos'@'localhost';

-- SET DEFAULT ROLE faz a role ficar ativa automaticamente no login.
SET DEFAULT ROLE 'Supervisor'@'%' TO 'rodrigo'@'localhost';
SET DEFAULT ROLE 'Professor'@'%' TO 'carlos'@'localhost';

-- Conferencia
SHOW GRANTS FOR 'rodrigo'@'localhost';
SHOW GRANTS FOR 'carlos'@'localhost';

-- 9. CONSULTAS COM JOIN

-- RELACIONAMENTO 1:1 
-- Aluno - Ficha_treino: cada aluno tem no maximo uma ficha
-- Alunos e o objetivo da ficha de cada um.
SELECT a.idAluno, a.nome, f.idFicha, f.objetivo, f.dataCriacao
FROM Aluno a
INNER JOIN Ficha_treino f ON f.idAluno = a.idAluno
ORDER BY a.nome;

-- Todos os alunos, inclusive os que ainda nao tem ficha (objetivo aparece NULL). Serve para achar quem precisa de ficha.
SELECT a.idAluno, a.nome, COALESCE(f.objetivo, 'SEM FICHA') AS objetivo
FROM Aluno a
LEFT JOIN Ficha_treino f ON f.idAluno = a.idAluno
ORDER BY a.idAluno;

-- RELACIONAMENTO 1:N 
-- Plano -> Aluno: um plano tem varios alunos; cada aluno tem um plano.
-- Alunos com nome e valor do plano.
SELECT a.nome AS aluno, p.nome AS plano, p.valor
FROM Plano p
INNER JOIN Aluno a ON a.idPlano = p.idPlano
ORDER BY p.nome, a.nome;

--  Quantos alunos cada plano tem, incluindo planos sem nenhum aluno (total 0).
SELECT p.nome AS plano, COUNT(a.idAluno) AS total_alunos
FROM Plano p
LEFT JOIN Aluno a ON a.idPlano = p.idPlano
GROUP BY p.idPlano, p.nome
ORDER BY total_alunos DESC;

-- Professor - Treino: um professor monta varios treinos.
SELECT pr.nome AS professor, t.nome AS treino, t.descricao
FROM Professor pr
INNER JOIN Treino t ON t.idProfessor = pr.idProfessor
ORDER BY pr.nome, t.nome;

-- Professor - Professor (autorrelacionamento 1:N): Um supervisor supervisiona varios professores.
SELECT p.nome AS professor, COALESCE(s.nome, '(sem supervisor)') AS supervisor
FROM Professor p
LEFT JOIN Professor s ON p.idSupervisor = s.idProfessor
ORDER BY p.idProfessor;

-- RELACIONAMENTO N:M 
-- Treino - Um treino tem varios exercicios; Um exercicio aparece em varios treinos.
-- Exercicios de cada treino com series e repeticoes.
SELECT t.idTreino, t.nome AS treino, t.descricao,
       e.nome AS exercicio, e.grupoMuscular, te.series, te.repeticoes
FROM Treino t
INNER JOIN Treino_exercicio te ON te.idTreino = t.idTreino
INNER JOIN Exercicio e ON e.idExercicio = te.idExercicio
ORDER BY t.idTreino, e.nome;

--  Exercicios que nao estao em nenhum treino
SELECT e.idExercicio, e.nome, e.grupoMuscular
FROM Exercicio e
LEFT JOIN Treino_exercicio te ON te.idExercicio = e.idExercicio
WHERE te.idTreino IS NULL
ORDER BY e.nome;

-- 10. CONSULTAS DE VERIFICACAO (nao alteram dados)
SELECT 'Plano' AS tabela, COUNT(*) AS total FROM Plano
UNION ALL SELECT 'Aluno', COUNT(*) FROM Aluno
UNION ALL SELECT 'Ficha_treino', COUNT(*) FROM Ficha_treino
UNION ALL SELECT 'Professor', COUNT(*) FROM Professor
UNION ALL SELECT 'Treino', COUNT(*) FROM Treino
UNION ALL SELECT 'Exercicio', COUNT(*) FROM Exercicio
UNION ALL SELECT 'Treino_exercicio', COUNT(*) FROM Treino_exercicio;
SELECT * FROM View_Alunos_Planos;
SELECT * FROM View_Treinos_Professores;
SELECT * FROM View_Alunos_Fichas;
SELECT * FROM View_Exercicios_Treinos;