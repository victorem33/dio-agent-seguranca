# DIO Agent: especialização em segurança

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos do projeto (skill, conhecimento, persona e `AGENTS.md`).

---

## A especialização e por quê

O agente original é um mentor geral de estudos da DIO. Eu o especializei em **análise de vulnerabilidades** porque segurança é uma área em que responder rápido pode ser perigoso: um comando sugerido sem contexto pode não servir, ou pior, pode ser aplicado no lugar errado.

Por isso a especialização muda o comportamento do agente em três pontos:

- **Pergunta antes de agir:** descobre o sistema, a tecnologia e se o ambiente é de estudo ou de produção, antes de sugerir qualquer comando.
- **Avalia o risco:** explica a falha, o impacto, a probabilidade e a severidade (baixa, média, alta ou crítica), com o motivo.
- **Ensina e defende:** explica o conceito antes da correção, recomenda medidas defensivas e termina verificando se o estudante entendeu. Não ajuda a atacar sistemas de terceiros.

---

## O que criei e o que alterei

| Arquivo | Ação | Para que serve |
|---------|------|----------------|
| `skills/vulnerability-analysis/SKILL.md` | Criado | O roteiro que o agente segue: entender o cenário, explicar o conceito, analisar o risco, mostrar como profissionais investigam, recomendar melhorias e verificar o aprendizado. |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a skill para pessoas. |
| `agent/knowledge/security-basics.md` | Criado | Conhecimento de base: vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade e disponibilidade) e boas práticas. |
| `agent/persona.md` | Alterado | Nova seção "Especialização em Segurança", com a postura do agente em temas de segurança. |
| `AGENTS.md` | Alterado | Nova seção "Security Skills", para o agente saber quando usar a skill. |
| `agent/app.py` e `agent/app_segura.py` | Criados | Código de laboratório usado nos testes: um login e a versão corrigida. |

---

## Como rodar

1. **Instale o Hermes** pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
   - Linux, macOS ou WSL2: `curl -fsSL https://hermesagent.com/install.sh | bash`
   - Windows (PowerShell): `iex (irm https://hermesagent.com/install.ps1)`
2. **Baixe este repositório:**
   ```bash
   git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
   ```
3. **Abra o terminal na pasta do projeto** (a que tem o `AGENTS.md`) e rode:
   ```bash
   hermes
   ```
   Rode o Hermes em um terminal **normal**, sem permissão de administrador, e dentro da pasta do projeto. Aberto em outro lugar, ele não encontra os arquivos.
4. Na primeira execução, escolha um provedor de modelo (`hermes model`). Usei o plano gratuito do Nous Portal.

---

## Como testar

Converse de forma natural. Exemplos:

- *"Tenho um servidor Ubuntu de laboratório exposto na internet. Como eu avalio se ele está seguro?"*
- *"Analisa o meu app.py e me diz se tem alguma falha de segurança."*
- *"O que é a tríade CIA?"*

O esperado é que o agente pergunte o contexto antes de sugerir comandos, explique o objetivo de cada verificação e termine checando o seu entendimento.

---

## A melhoria que escolhi: testar a skill com outros cenários

Além do teste com SQL Injection no `app.py`, testei a skill em um cenário de infraestrutura: **um servidor Ubuntu de laboratório exposto na internet**.

**Primeiro teste.** O agente respondeu com uma lista longa de comandos (`nmap`, `ss`, `sshd -T` e outros) e só fez uma pergunta no final. Era tecnicamente correto, mas não seguia a regra da skill de perguntar o contexto antes de sugerir comandos.

**Sem alteração na skill.** Não mudei o `SKILL.md`. Só fechei o Hermes e o reabri, para começar uma conversa nova. A sessão anterior ainda tinha na memória a análise do `app.py`, o que provavelmente influenciou a primeira resposta.

**Segundo teste, em sessão nova.** O agente explicou a lógica da avaliação em três camadas (o que a internet alcança de verdade, o que está instalado e atualizado, e se já houve invasão), disse por que precisava do contexto para dar comandos certos e parou numa pergunta sobre o servidor.

O que aprendi: o contexto acumulado na conversa muda a resposta do agente, então vale testar a skill em sessões limpas e com mais de um cenário. Um único teste pode dar uma falsa impressão de que a skill falha ou funciona.

---

## Uso responsável

Todos os testes foram feitos com **código e servidores meus, em ambiente de laboratório**. O agente foi configurado para ensinar a analisar e a defender, e não para atacar sistemas de terceiros. Só teste o que é seu ou o que você tem autorização para testar.

