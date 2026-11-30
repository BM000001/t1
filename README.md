# Campanha Presidencial — IA Responsável

Jogo de Introdução a Algoritmos em Python e Pygame. Você interpreta um candidato fictício. A assessora Mara acompanha a campanha por cinco regiões até o debate final e a apuração.

**Publicação estável** — https://bm000001.github.io/t1/. A versão candidata é compilada como artefato do GitHub Actions. A publicação pelo workflow está vinculada à branch `main`.

## Jogar no computador

Recomendado Python 3.12. Na pasta do repositório:

```bash
python -m venv .venv
```

Ative com `source .venv/bin/activate` no Linux/macOS ou `.venv\Scripts\Activate.ps1` no PowerShell. Depois:

```bash
python -m pip install -r requirements.txt
python main.py
```

Após a instalação, o jogo desktop funciona sem internet. Recorde e histórico são gravados em `data/recorde.txt` e `data/historico.txt` ao terminar uma partida. Se a gravação falhar, a campanha segue com o recorde em memória.

## Jogar

- Escolha qualquer região inicial. As demais abrem ao alcançar 40% dos pontos máximos da região inicial ou concluir as missões regulares dela.
- Selecione a resposta ou os elementos solicitados e confirme. O feedback explica o gabarito.
- Acerto dá +20 pontos e erro dá −10. O debate final abre após 23 missões. A eleição é apurada na 24ª, com meta de 264 dos 480 pontos possíveis.
- Use mouse ou toque. Tab e Shift+Tab movem o foco, Espaço aciona, Enter confirma ou avança do feedback e Esc retorna. O botão de som fica no cabeçalho. As duas missões sonoras têm transcrição e contexto.
- O apoio é um indicador fictício calculado a partir dos pontos. Os candidatos, casos, marcas e resultados são fictícios.

## Compilar e testar a web

```bash
python -m pip install pygbag==0.9.2
bash scripts/build_web.sh
python -m http.server 8000 --directory build/web
```

Abra http://localhost:8000 para carregar o jogo. Em celular, prefira a orientação horizontal. O runtime Pygbag vem de um CDN e pode exigir conexão. O navegador guarda o recorde na memória da aba durante a sessão.

Execute a suíte com `python -m unittest discover -s tests -v`. Para o ensaio opcional no navegador, instale `playwright` e `Pillow`, instale os navegadores com `python -m playwright install chromium webkit`, e execute `python scripts/verificar_web.py` com o servidor rodando.

## Código e apresentação

| Caminho | Conteúdo |
| --- | --- |
| `main.py` | Inicialização, eventos, navegação e loop |
| `config.py`, `dados.py` | Constantes e banco de missões |
| `funcoes.py` | Validação, progressão, pontuação e arquivos TXT |
| `telas.py`, `minigames.py` | Interface, sete mecânicas e reprodução de áudio |
| `assets/`, `tests/`, `scripts/` | Mídias, testes e compilação web |

- [Explicação do código](docs/EXPLICACAO_CODIGO.md)
- [Roteiro da apresentação](docs/APRESENTACAO.md)
- [Perguntas do professor](docs/PERGUNTAS_PROFESSOR.md)
- [Procedência dos recursos](docs/RECURSOS.md)
- [Auditoria e comparação com a versão publicada](docs/AUDITORIA.md)
- [Capturas das interfaces, incluindo a edição anterior](docs/capturas/interfaces.webp)

## Recursos de acesso e desafios

No CAPTCHA, use **Exibir descrições** se precisar dos rótulos dos cartões. Os pares de comparação têm procedência acadêmica documentada.

## Homologação da candidata

A CI da branch `feature/final-game` compila o pacote candidato e publica exclusivamente os arquivos estáticos em `preview-web`, incluindo `revisao.txt` para identificar o commit de origem. A branch `main` continua sendo a única fonte da publicação GitHub Pages estável. O ensaio Chromium/WebKit é executado em job separado; capturas completas ficam nos artefatos da CI.

## Fluxo regional contínuo

Escolher uma região abre a primeira missão disponível. Depois do feedback, Próxima missão abre automaticamente a seguinte. O mapa volta apenas ao concluir as missões disponíveis da região. Se Centro-Oeste for visitado antes das outras regiões, o debate final fica separado até as 23 missões regulares terminarem. Pausar permite voltar ao menu e retomar sem perda de progresso. As questões textuais de escolha única têm quatro alternativas; as comparações têm duas imagens; seleção múltipla conserva a sua mecânica.

Os três desafios de imagens agora usam seis JPEGs de estudo acadêmico, três fotografias e três imagens geradas por IA, com rótulos revelados no feedback e atribuição em docs/RECURSOS.md. A dificuldade das três comparações é marcada como Difícil.

## Revisão após teste no celular

Todas as missões de distribuição de créditos foram substituídas por decisões práticas sobre IA (CO1, N2 e ND2). O jogo mantém 24 missões e sete mecânicas. A missão S4 agora compara um relatório com o número inventado pelo chatbot. A tela de chat mostra a fonte e a resposta lado a lado, com quatro opções abaixo. O ajuste de texto usa fontes menores apenas quando necessário para respeitar o espaço disponível.

## Salvamento no navegador

O localStorage guarda automaticamente a campanha, as escolhas em andamento, o resultado, o recorde e as preferências de som e descrições. Ao recarregar o mesmo endereço no mesmo navegador, a partida é retomada na tela salva. Uma nova partida substitui o progresso anterior, preservando o recorde e as preferências. Não há sincronização entre aparelhos ou endereços. Limpar os dados do site ou usar navegação privada pode apagar ou impedir o salvamento. No desktop continuam os arquivos TXT de recorde e histórico.

## Áudio e correção

A versão web inclui áudio WAV via Web Audio, liberado no primeiro gesto do usuário; a compilação exige `ffmpeg`. Os botões, acertos e erros têm efeitos e as gravações permanecem disponíveis com transcrição. Ao errar, a tela mostra a opção selecionada, o gabarito completo e a explicação. A revisão final também apresenta a resposta correta.

A trilha instrumental retrô original toca em repetição com volume baixo, reduzido nas missões de áudio. O controle de som silencia também a trilha.

## Reações de meme

Após confirmar, o jogo alterna quatro frases de acerto e quatro de erro, com reações especiais na apuração. A trilha diminui no feedback e na apuração. Efeitos de gravações licenciadas substituem as vozes sintetizadas nas reações e são preparados na CI para integrar a versão web. Para desktop, copie os WAVs do artefato `reacoes-audio-desktop` para `assets/audios/`, ou instale FFmpeg (a preparação inicial requer internet) e execute `python scripts/gerar_reacoes.py`. Sem esses WAVs, o desktop usa os efeitos sonoros básicos e mantém as frases na tela. Não há uso de gravações originais de memes.

## Epílogo

Após a última resposta, uma história em pixel art apresenta cinco quadros de vitória ou três de derrota. Cada quadro avança após 5,5 segundos ou pelo botão Próximo quadro. Pular história abre o placar. O progresso do epílogo é salvo no navegador.
