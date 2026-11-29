# Perguntas do professor

1. **Qual função devolve o estado inicial?** `nova_partida` retorna um dicionário com tela, pontos, regiões, respostas e preferências.
2. **Por que usar dicionário para as missões?** Campos como `titulo`, `territorio` e `feedback` têm nomes e funções diferentes.
3. **Como buscar uma missão?** `POR_ID["N1"]` acessa a missão usando o ID como chave.
4. **Onde estão todas as missões em ordem?** Na lista `MISSOES` em `dados.py`.
5. **Qual índice representa a opção C?** O índice 2, porque a primeira posição é zero.
6. **O que é parâmetro?** Um nome usado na definição de uma função, como `regiao` em `escolher_regiao(estado, regiao)`.
7. **O que essa função retorna?** `True` quando a região está disponível e foi selecionada. Caso contrário, `False`.
8. **Onde começa um novo quadro?** No início do `while rodando` de `main`, calculando a área lógica.
9. **Como o jogo encerra?** O evento `pygame.QUIT` define `rodando = False`.
10. **O que um evento contém?** Tipo e dados do acionamento, como posição de clique ou código da tecla.
11. **Como a interface identifica um clique?** Cada botão ativo guarda seu retângulo. `collidepoint` testa a coordenada convertida.
12. **Como evita o toque duplicado?** O jogo atende o evento de dedo e ignora eventos de mouse marcados como originados pelo toque.
13. **Por que a resolução lógica permanece fixa?** O desenho usa as mesmas medidas e a área externa é escalada mantendo proporção.
14. **Como calcula posição de um cartão?** `indice % 3` informa a coluna e `indice // 3` a linha.
15. **Como desmarca um cartão?** Quando o índice já está na lista, `remove` apaga sua ocorrência.
16. **Como corrige escolhas fora de ordem?** `sorted` cria listas ordenadas para comparar; as listas originais permanecem intactas.
17. **Quais três validadores o jogo usa?** Escolha única, seleção múltipla e orçamento.
18. **Como evita crédito negativo?** `ajustar_orcamento` verifica a categoria e o total antes de alterar o valor.
19. **Como usa o operador módulo no orçamento?** Exige resto zero ao dividir o valor pelo passo de dez.
20. **Como verifica mínimo de cada categoria?** `enumerate` fornece índice e mínimo para comparar com o valor naquela posição.
21. **Qual o máximo de pontos?** `len(MISSOES) * PONTOS_ACERTO`, que vale 480 com 24 missões.
22. **Como evita nota duplicada?** `disponivel` impede confirmar um ID já presente em `estado["respostas"]`.
23. **Por que copiar a lista da resposta?** Para que alterações futuras da seleção não mudem o histórico daquela missão.
24. **Quando outras regiões abrem?** Com 40% dos pontos máximos regionais ou ao concluir todas as missões regulares da região inicial.
25. **E se a região inicial for Centro-Oeste?** CO6 fica fora da lista de missões regulares exigida para expandir.
26. **Quando CO6 abre?** Quando as outras 23 respostas já estão registradas.
27. **Terminar com 17 acertos dá quanto?** `17 * 20 + 7 * (-10) = 270`, acima da meta de 264.
28. **E com 16 acertos?** `16 * 20 + 8 * (-10) = 240`, abaixo da meta.
29. **Como o jogo salva o histórico?** Abre `historico.txt` com modo `"a"`, e escreve o resultado e as respostas.
30. **O que ocorre se o recorde estiver corrompido?** A leitura retorna zero quando o texto é inválido ou o valor fica fora do intervalo.
31. **Quando as fontes são carregadas?** Antes do laço principal. Imagens e áudio entram em caches ao primeiro uso.
32. **Como o áudio é interrompido?** O canal de `pygame.mixer` recebe `stop()`. A missão preserva a transcrição na tela.
33. **O que o `asyncio.sleep(0)` faz?** Cede controle ao runtime, permitindo que o navegador processe outras tarefas entre quadros.
34. **O chatbot consulta uma IA de verdade?** O texto e a referência estão escritos em `dados.py`. O jogo compara a escolha do jogador com o gabarito.
35. **Como uma nova partida limpa a anterior?** `acionar` esvazia o estado antigo e o preenche com o resultado de `nova_partida`, mantendo recorde e som.

**Como o jogo escolhe a próxima questão?** A função `proxima_missao` percorre o banco da região em ordem, com um `for`, e devolve a primeira missão disponível. Quando nenhuma sobra, devolve `None` e a interface retorna ao mapa.
