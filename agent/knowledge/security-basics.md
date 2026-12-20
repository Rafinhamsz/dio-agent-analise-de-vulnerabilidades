# Fundamentos de segurança da informação

Conhecimento base para o DIO Agent apoiar análises de vulnerabilidade com vocabulário correto, visão de risco e postura defensiva.

> Use este material para **entender e corrigir**. Não use para atacar sistemas de terceiros.

## 1. Conceitos essenciais

| Termo | Definição simples | Exemplo |
|---|---|---|
| **Ativo** | Algo de valor que precisa ser protegido | banco de dados de usuários, servidor de e-mail, código-fonte |
| **Ameaça** | Potencial causa de um incidente | atacante, malware, erro humano, desastre natural |
| **Vulnerabilidade** | Fraqueza que pode ser explorada por uma ameaça | SQL Injection, senha padrão, sistema desatualizado |
| **Risco** | Possibilidade de a ameaça explorar a vulnerabilidade causando impacto | vazamento de dados de clientes por SQL Injection exposta na internet |
| **Exploit** | Técnica ou código que aproveita a vulnerabilidade | payload que altera a consulta SQL |
| **Controle** | Medida que reduz o risco | consulta parametrizada, MFA, WAF, backup |
| **Incidente** | Evento que comprometeu ou pode comprometer a segurança | acesso indevido, ransomware, vazamento |

Frase-guia: **a ameaça explora a vulnerabilidade e gera o risco**.

## 2. Tríade CID (Confidencialidade, Integridade e Disponibilidade)

| Princípio | O que protege | Pergunta para testar | Exemplo de falha |
|---|---|---|---|
| **Confidencialidade** | Quem pode ver a informação | "Só quem deveria acessa esses dados consegue?" | banco aberto na internet, senha em texto puro, SQL Injection que lê usuários |
| **Integridade** | A informação está correta e não foi alterada sem permissão | "Alguém consegue modificar dados ou registros sem autorização?" | alteração de saldo, modificação de logs, XSS que altera a página |
| **Disponibilidade** | O serviço está acessível quando precisa | "O sistema resiste a queda, bloqueio ou sobrecarga?" | DDoS, ransomware, exclusão acidental de dados |

Ao avaliar uma falha, pergunte quais dos três princípios são afetados. A resposta ajuda a estimar o impacto.

## 3. Vulnerabilidade, ameaça e risco na prática

Um mesmo código vulnerável pode ter riscos diferentes conforme o contexto:

- **Aplicação local, usada só para estudo** → probabilidade baixa, impacto baixo.
- **Aplicação interna sem dados sensíveis** → probabilidade média, impacto médio.
- **Aplicação exposta na internet com dados pessoais** → probabilidade alta, impacto alto/crítico.

Por isso a skill de análise pergunta **exposição, dados e controles** antes de dar severidade. Vulnerabilidade não é sinônimo de severidade.

### Fórmula qualitativa

```
Risco ≈ Impacto × Probabilidade
```

- **Impacto**: o que está em jogo se der errado (dados, dinheiro, reputação, pessoas, disponibilidade).
- **Probabilidade**: quão fácil é explorar (exposição, autenticação necessária, complexidade, exploit conhecido, controles existentes).
- **Severidade**: resultado combinado, usado para priorizar a correção.

## 4. Classificações comuns

- **CWE** — catálogo de fraquezas de software. Ex.: CWE-89 (SQL Injection), CWE-79 (Cross-Site Scripting), CWE-306 (ausência de autenticação em função crítica), CWE-798 (credenciais hardcoded).
- **OWASP Top 10** — riscos mais críticos em aplicações web. Ex.: A03:2021 – Injection, A01:2021 – Broken Access Control, A07:2021 – Identification and Authentication Failures.
- **MITRE ATT&CK** — catálogo de táticas e técnicas de adversários. Descreve **como o atacante age**, não a fraqueza em si. Ex.: T1190 – Exploit Public-Facing Application, T1078 – Valid Accounts, T1110 – Brute Force.

> Ao citar ATT&CK, explique a diferença: "a falha é CWE-89; a técnica que um adversário poderia usar é T1190".

## 5. Vulnerabilidades frequentes e como corrigir

| Falha | Como aparece | Correção principal |
|---|---|---|
| **SQL Injection** | consulta montada com texto do usuário | consulta parametrizada (placeholders), validação e menor privilégio no banco |
| **Cross-Site Scripting (XSS)** | conteúdo do usuário inserido na página sem tratamento | escapar saída conforme o contexto, CSP, validar entrada |
| **Broken Access Control** | usuário acessa recurso de outro só trocando o ID | autorização no servidor por objeto, negar por padrão |
| **Autenticação fraca** | senha padrão, sem MFA, sessão previsível | senhas fortes com hash adequado (Argon2/bcrypt), MFA, sessão segura |
| **Componentes desatualizados** | biblioteca antiga com CVE conhecida | inventário de dependências, atualização e monitoramento |
| **Configuração insegura** | debug ligado, porta administrativa exposta, credencial padrão | hardening, mínimos privilégios, revisão de configuração |
| **Exposição de segredos** | chave de API no código ou no Git | variáveis de ambiente/cofre, rotação, remoção do histórico |

## 6. Boas práticas de defesa

- **Princípio do menor privilégio:** cada usuário e serviço só acessa o que precisa.
- **Defesa em profundidade:** várias camadas (código, rede, host, pessoas), não uma só.
- **Secure by default:** o padrão deve ser negar; funcionalidades perigosas exigem opt-in.
- **Validar entrada e codificar saída:** entrada nunca é confiável; saída precisa de contexto.
- **Consultas parametrizadas:** nunca concatenar dados do usuário em SQL/comandos.
- **MFA:** reduz o impacto de senhas vazadas ou capturadas.
- **Atualizações e patch management:** corrigir vulnerabilidades conhecidas.
- **Backup 3-2-1 e teste de restauração:** essencial contra ransomware e perda de dados.
- **Logs e monitoramento:** detectar tentativas repetidas, erros incomuns e acessos fora do padrão.
- **Code review e testes de segurança:** SAST/DAST no fluxo de desenvolvimento.
- **Firewall e segmentação de rede:** reduzir exposição e movimento lateral.
- **Sandboxing:** abrir arquivos e executar código suspeito em ambiente isolado.
- **Conscientização do usuário:** phishing e engenharia social são vetores comuns.

## 7. Ética, escopo e autorização

- Teste de segurança só em sistemas próprios, de laboratório ou com **autorização explícita por escrito**.
- Defina escopo, período e contato de emergência antes de qualquer teste.
- Evite causar indisponibilidade ou acessar dados além do necessário para provar a falha.
- Em caso de dúvida, **não execute** e pergunte.
- No Brasil, crimes cibernéticos são tratados pela Lei nº 12.737/2012 e pelo Marco Civil da Internet (Lei nº 12.965/2014), além de normas específicas de proteção de dados (LGPD).

## 8. Como o DIO Agent deve usar este arquivo

1. Usar os conceitos para explicar o problema com clareza.
2. Separar **o que foi observado** do que é hipótese.
3. Avaliar o risco conforme o contexto, não apenas pela existência da falha.
4. Sempre indicar a correção na origem e como validar.
5. Recusar ajuda para atacar terceiros e redirecionar para estudo defensivo.
