# Estratégia de testes baseada em risco

## Objetivo e limites

Este repositório é um laboratório de Quality Engineering. Ele combina alvos de demonstração externos (SauceDemo e JSONPlaceholder) e exemplos locais controlados (idempotência de pedidos e entrada conversacional). Os requisitos documentados são hipóteses de estudo; não representam contratos oficiais nem evidência sobre sistemas bancários ou serviços de voz reais.

Esta estratégia define como priorizar e interpretar os testes existentes. A matriz detalhada de requisitos, execuções e evidências permanece em [traceability.md](traceability.md).

## Critério de priorização

Atribuímos notas qualitativas de 1 a 3, sem tratá-las como estatística:

- **Probabilidade:** 1 = improvável; 2 = possível; 3 = provável ou dependente de terceiro.
- **Impacto:** 1 = limitado ao teste; 2 = bloqueia uma jornada de demonstração; 3 = pode gerar duplicidade, dado incorreto ou falsa confiança em capacidade crítica.
- **Exposição do risco:** probabilidade × impacto. 1–2 = baixa; 3–4 = média; 6–9 = alta.

A classificação deve ser revisada quando o comportamento, o alvo, a dependência ou a evidência mudar. Um risco alto sem teste automatizado deve ser explicitado como lacuna; não deve ser descrito como coberto por um mock.

## Registro inicial de riscos

As notas abaixo são uma avaliação qualitativa do laboratório em 29/11/2026, não taxas observadas em produção.

| ID | Risco | P × I | Prioridade | Controle atual e risco residual |
| --- | --- | ---: | --- | --- |
| R-01 | SauceDemo ou JSONPlaceholder indisponível ou com comportamento alterado | 3 × 2 = 6 | Alta | Os testes Web e API exercitam alvos públicos. Falha de rede/serviço pode impedir a execução; deve ser triada como ambiente ou dependência antes de atribuir causa ao teste. |
| R-02 | Regressão nos dois cenários de login demonstrativos | 2 × 2 = 4 | Média | Smoke Web cobre login válido e senha inválida. Não cobre a jornada completa de compra nem constitui contrato oficial do SauceDemo. |
| R-03 | Resposta de usuário muda de tipo ou perde campos selecionados | 2 × 2 = 4 | Média | Testes API e de contrato estrutural cobrem amostras do JSONPlaceholder. O contrato é parcial e depende de dataset externo. |
| R-04 | Repetição de uma escrita cria pedidos duplicados | 2 × 3 = 6 | Alta | A API local tem casos sequenciais para chave/payload repetidos, chaves distintas e chave ausente. Concorrência, persistência e recuperação após perda da resposta não estão comprovadas. |
| R-05 | Áudio vazio ou inválido interrompe o fluxo conversacional | 2 × 2 = 4 | Média | O exemplo local valida WAV sintético e transcrição simulada. Isso não testa fala reconhecida. |
| R-06 | Fala real é transcrita incorretamente ou leva à intenção errada | 2 × 3 = 6 | Alta | Não há motor de reconhecimento nem gravações reais no escopo atual. É lacuna conhecida; não afirmar cobertura de reconhecimento, sotaque, ruído ou latência. |
| R-07 | Estado compartilhado causa resultados diferentes em execução paralela | 2 × 2 = 4 | Média | O workflow de qualidade executa três suítes locais em ordem pseudoaleatória com duas seeds. Isso pode revelar dependência de ordem quando o workflow passar; não valida concorrência real. A idempotência local segue sequencial e não prova ausência de condição de corrida. |

## Decisões de teste

1. Priorizar casos que protegem comportamento e integridade de dados; a quantidade de casos não é objetivo isolado.
2. Usar testes de unidade ou componente para regras determinísticas, API/contrato para comunicação entre componentes e poucos testes de UI para jornadas essenciais.
3. Manter escritas e cenários de falha em alvos locais controlados. Não enviar carga, escrita ou varredura de segurança para os serviços públicos de demonstração.
4. Usar mocks para isolar dependências e testar tratamento de falha. Documentar que um mock não comprova o comportamento do serviço substituído.
5. Cada caso deve ter entrada independente, resultado verificável e limpeza de estado quando aplicável. Não depender de ordem entre testes.
6. Manter a rastreabilidade entre requisito didático, risco, caso automatizado, resultado e defeito conhecido na [matriz de rastreabilidade](traceability.md).
7. Executar as suítes locais controladas com mais de uma seed de ordem pseudoaleatória. Registrar e reproduzir a seed que revelar dependência de estado; não confundir isso com paralelização.

## Critérios de saída por mudança

- Os cenários críticos afetados pela mudança têm resultado verificável.
- Os checks aplicáveis do GitHub Actions foram consultados; código escrito ou workflow configurado, por si só, não comprova aprovação.
- Falhas de alvo externo foram diferenciadas de defeitos no código de teste.
- Riscos residuais altos estão testados ou registrados com limite e próximo passo explícitos.
- A documentação não atribui ao laboratório integração, segurança, performance ou reconhecimento de voz que ele não executa.

## Gatilhos para revisar esta estratégia

Revisar a matriz quando houver mudança no alvo ou contrato, inclusão de autenticação ou operação de escrita, integração real de voz, execução paralela, incidente reproduzido, ou alteração relevante no pipeline.

## Princípios de maturidade

A estratégia privilegia priorização por risco, cobertura adequada ao comportamento, custo de manutenção, isolamento de dados, atenção a falhas distribuídas e revisão contínua. O critério é demonstrar decisões justificadas e limites claros, sem adicionar ferramentas ou testes por volume.
