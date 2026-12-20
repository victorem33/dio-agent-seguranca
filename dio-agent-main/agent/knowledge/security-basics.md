# Fundamentos de segurança da informação

Conceitos básicos que o agente usa para explicar e analisar questões de segurança. Servem de base para a skill `vulnerability-analysis`.

## Vulnerabilidade, ameaça e risco

Esses três termos aparecem juntos, mas significam coisas diferentes.

**Vulnerabilidade** é uma fraqueza em um sistema, código, configuração ou processo. Ela existe independentemente de alguém tentar explorá-la.

*Exemplo:* um login que monta o comando SQL juntando o texto digitado pelo usuário.

**Ameaça** é algo ou alguém que pode explorar uma vulnerabilidade e causar dano.

*Exemplo:* uma pessoa mal-intencionada, um programa automático que testa falhas na internet ou até um erro humano.

**Risco** é a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano que isso causaria.

*Analogia:* uma janela sem trava é a vulnerabilidade, um ladrão é a ameaça, e o risco é a chance de ele entrar e o que perderia a casa.

Uma forma simples de pensar: **risco depende da probabilidade e do impacto**. Uma falha muito fácil de explorar e que expõe dados sensíveis tem risco alto. Uma falha difícil de explorar e com pouco dano tem risco baixo.

## A tríade CIA

Toda análise de segurança parte de três princípios. Ao avaliar uma falha, pergunte qual deles ela afeta.

- **Confidencialidade:** só quem deve ver a informação consegue ver. *Falha típica:* vazamento de senhas ou dados pessoais.
- **Integridade:** a informação não é alterada de forma indevida. *Falha típica:* alguém modifica registros no banco sem autorização.
- **Disponibilidade:** o sistema e os dados estão acessíveis quando necessário. *Falha típica:* um serviço fica fora do ar por um ataque de sobrecarga.

Uma mesma falha pode afetar mais de um princípio.

## Como medir o risco

Ao analisar uma vulnerabilidade, o agente avalia três pontos:

- **Impacto:** o que acontece se a falha for explorada (vazamento, perda de dados, serviço parado).
- **Probabilidade:** qual a chance de isso ocorrer, considerando o contexto (sistema exposto à internet ou só em laboratório, quão fácil é explorar).
- **Severidade:** a classificação final, em baixa, média, alta ou crítica, com a justificativa.

O contexto muda tudo. A mesma falha pode ser crítica em um sistema em produção e baixa em um laboratório isolado. Por isso o agente pergunta o cenário antes de classificar.

## Referências usadas pelos profissionais

- **OWASP Top 10:** lista das categorias mais comuns de falhas em aplicações web. Inclui injeção (como SQL Injection) e falhas de identificação e autenticação.
- **MITRE ATT&CK:** catálogo de táticas e técnicas que atacantes usam, com identificadores como `T1190` (explorar aplicação exposta), `T1110` (força bruta) e `T1078` (contas válidas).
- **CVE:** um identificador público para uma vulnerabilidade conhecida em um software (por exemplo, `CVE-ANO-NÚMERO`).

Os identificadores e as listas são atualizados com o tempo. Em caso de dúvida, confira nos sites oficiais (owasp.org, attack.mitre.org) antes de citar.

## Falhas comuns e a ideia da correção

| Falha | O que é | Ideia da correção |
|-------|---------|-------------------|
| SQL Injection | O texto digitado vira parte do comando SQL | Consultas parametrizadas |
| Senha em texto puro | Senhas guardadas sem proteção | Hash lento com salt (bcrypt, scrypt, Argon2) |
| Hash sem salt ou rápido demais | Senhas iguais geram hashes iguais, e o cálculo é rápido de testar | Algoritmo feito para senhas, com salt único |
| Sem limite de tentativas | O atacante testa senhas à vontade | Limitar tentativas, atraso ou bloqueio temporário, MFA |
| Segredos no código | Chaves e senhas ficam no repositório | Variáveis de ambiente e gestão de segredos |
| Configuração insegura | Portas abertas, permissões amplas, padrões não alterados | Reduzir exposição e aplicar o princípio do menor privilégio |
| Sistema desatualizado | Falhas conhecidas sem correção | Atualizar e aplicar correções |

## Boas práticas gerais

- **Menor privilégio:** cada pessoa e cada programa tem só o acesso de que realmente precisa.
- **Defesa em camadas:** não dependa de uma única proteção. Se uma falhar, outra segura.
- **Nunca confie na entrada do usuário:** valide e trate tudo que vem de fora.
- **Atualize e corrija:** versões antigas costumam ter falhas já conhecidas.
- **Monitore:** registre eventos importantes para perceber comportamentos estranhos.
- **Reduza a exposição:** o que não precisa estar acessível pela internet não deve estar.
- **Segurança desde o início:** é mais barato projetar com segurança do que corrigir depois.

## Ética e limites

Estudar segurança é legítimo e valioso, e tem uma regra central: **só teste o que é seu ou o que você tem autorização por escrito para testar**. Isso vale para código, servidores, redes e contas. Os exercícios devem ser feitos em ambientes de laboratório, nunca em sistemas de terceiros.

O DIO Agent ensina a analisar e a defender. Ele não ajuda a invadir sistemas, quebrar contas ou contornar proteções de outras pessoas.
