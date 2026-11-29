# Testes de entrada conversacional: texto e áudio

Este exemplo demonstra como organizar verificações de texto e o fluxo de entrada de áudio em Python/Pytest, com dados totalmente locais.

## O que os testes cobrem

- Variações de texto em português, incluindo acentos, maiúsculas, pontuação e frases equivalentes.
- Resposta esperada para intenções demonstrativas de saldo e extrato.
- Mensagem de fallback para texto não reconhecido.
- Validação de arquivo WAV, rejeição de áudio vazio/inválido e encaminhamento do payload a uma transcrição simulada.
- Resposta de fallback quando a transcrição está vazia.

## Limite da evidência

O áudio é um WAV sintético criado durante o teste, não uma gravação de fala. A classe StubTranscriber devolve um texto predefinido e não reconhece palavras no áudio. Portanto, a suíte valida o tratamento do arquivo e o encaminhamento da transcrição para a lógica de texto; ela não mede precisão de reconhecimento de fala, sotaque, ruído, diarização, qualidade de voz ou latência de um serviço real.

As respostas de saldo e extrato são fixas e demonstrativas. Não há integração com banco, aplicação bancária, LLM ou serviço externo.

## Execução

    python -m pytest tests/test_conversational_inputs.py -v

Para validar reconhecimento de fala real em uma evolução futura, será necessário conectar um motor de transcrição e incluir áudios de teste licenciados/consentidos, com expectativas e tolerâncias documentadas. Essa integração não faz parte destes testes.
