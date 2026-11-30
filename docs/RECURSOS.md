# Procedência e uso dos recursos

| Recurso | Origem e licença |
| --- | --- |
| `imagens/jogador.png`, `favicon.png` | Acervo do repositório BM000001/t1, recuperado do pacote original no caso do jogador. A versão consultada não especifica licença pública. Reutilização dentro do próprio projeto. |
| `imagens/gabinete.png`, `assessora.png`, `apresentador.png` | Arte pixel original desta entrega, desenhada em grade digital para o projeto. Uso autorizado no projeto, sem atribuição externa. |
| `imagens/{antena,cacto,moinho,casa,nuvem}.png` | Cartões pixel originais. Produzidos para os exercícios fictícios de seleção. Uso autorizado no projeto. |
| `imagens/amazonia_*.png`, `fabrica_*.png`, `praca_*.png` | Ilustrações originais produzidas em pares. Foram acrescentados pontos luminosos, um braço robótico e público, respectivamente. São materiais didáticos, sem fotografia de evento ou pessoa real. Uso autorizado no projeto. |
| Mapa e painéis pixel | Polígonos e formas desenhados no código para esta entrega. O mapa é esquemático. Uso autorizado no projeto. |
| `audios/*.ogg` | Quatro falas fictícias produzidas previamente com eSpeak 1.48 em português brasileiro e convertidas com FFmpeg. ND4 inclui um corte feito a partir da própria íntegra. SE2 usa duas sínteses e filtragem em uma delas. O jogo distribui as gravações autorais, sem o executável do sintetizador. Uso autorizado no projeto. |
| `fontes/NotoSans-*.ttf`, `NotoSansMono-Bold.ttf` | Família Noto, proveniente de fonts-noto-core no Debian. SIL Open Font License 1.1. Avisos em `assets/fontes/LICENCAS.txt`. |

A transcrição e o contexto dos arquivos estão em `dados.py`. As referências de atas, editais e boletins fazem parte da ficção. O jogo utiliza recursos locais no desktop.

Referências técnicas de procedência — [repositório original](https://github.com/BM000001/t1) · [Noto](https://github.com/notofonts/latin-greek-cyrillic) · [eSpeak](https://espeak.sourceforge.net/) · [FFmpeg](https://ffmpeg.org/)

## Polimento

As variantes espelhadas dos cartões CAPTCHA são transformações locais das artes originais, armazenadas no cache. Os painéis de transmissão, conversa, dossiê e comentários são desenhados com formas do Pygame. O indicador de áudio é decorativo, não uma forma de onda analisada. Ainda não foram incorporadas fotografias de procedência verificada ou imagens geradas por IA: as comparações continuam sendo ilustrações editadas, sem atribuição falsa de origem.

## Fotografias e imagens sintéticas (revisão atual)

Os seis JPEGs abaixo substituem as ilustrações nas três missões. Fonte: Mirko Casu, Luca Guarnera, Ignazio Zangara, Pasquale Caponnetto e Sebastiano Battiato (2025), *A (Mid)journey Through Reality: Assessing Accuracy, Impostor Bias, and Automation Bias in Human Detection of AI-Generated Images*, DOI https://doi.org/10.1155/hbe2/9977058. Acervo https://github.com/mirkocasu/a-mid-journey-through-reality, licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), conforme README e manifesto. Arquivos copiados sem alterar pixels, renomeados e exibidos em escala proporcional. Pessoas das fotografias não representam candidatos, apoiadores ou eventos da campanha; são estímulos de treinamento de mídia.

| Arquivo local | Original (`stimuli/alpha/`) | Procedência documentada |
|---|---|---|
| n1_a.jpg | [14_m.jpg](https://github.com/mirkocasu/a-mid-journey-through-reality/blob/main/stimuli/alpha/14_m.jpg) | Midjourney v6 |
| n1_b.jpg | [01_real.jpg](https://github.com/mirkocasu/a-mid-journey-through-reality/blob/main/stimuli/alpha/01_real.jpg) | Fotografia |
| s3_a.jpg | [03_real.jpg](https://github.com/mirkocasu/a-mid-journey-through-reality/blob/main/stimuli/alpha/03_real.jpg) | Fotografia |
| s3_b.jpg | [12_m.jpg](https://github.com/mirkocasu/a-mid-journey-through-reality/blob/main/stimuli/alpha/12_m.jpg) | Midjourney v6 |
| se1_a.jpg | [02_mm.jpg](https://github.com/mirkocasu/a-mid-journey-through-reality/blob/main/stimuli/alpha/02_mm.jpg) | Midjourney v6 + Magnific AI |
| se1_b.jpg | [07_real.jpg](https://github.com/mirkocasu/a-mid-journey-through-reality/blob/main/stimuli/alpha/07_real.jpg) | Fotografia |

Os rótulos vêm do manifesto do estudo. A aparência sozinha não comprova origem.

## Trilha original

`assets/audios/trilha.wav`: composição instrumental original criada para o projeto, com timbres de ondas quadradas suaves, baixo sintetizado e percussão eletrônica simples. Não reproduz temas de Mario ou de outros jogos comerciais. Loop de 16 compassos, 150 BPM. Uso autorizado no projeto.

## Reações humorísticas

Dez efeitos curtos preparados a partir das gravações abaixo. O script `scripts/gerar_reacoes.py` baixa os originais na compilação, recorta, ajusta volume e converte para WAV mono. As frases de meme permanecem como legendas, não são faladas. Nenhum áudio original de meme cuja licença não esteja confirmada é usado.

| Fonte | Autor | Licença |
|---|---|---|
| [Applause II](https://commons.wikimedia.org/wiki/File:Applause_ii.ogg) | thore | Domínio público |
| [Small group laughter](https://commons.wikimedia.org/wiki/File:Small_group_laughter.ogg) | Ch0cchi | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) |
| [Sad Trombone](https://commons.wikimedia.org/wiki/File:Sad_Trombone.wav) | Sad Tromboner | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [Ahhh](https://commons.wikimedia.org/wiki/File:UncleSigmund_-_ahhh_(cc0)_(freesound).mp3) | UncleSigmund | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [Whoot](https://commons.wikimedia.org/wiki/File:Whoot_sound.ogg) | MJL | Domínio público |
| [Cartoon Laugh](https://commons.wikimedia.org/wiki/File:Cartoon_Laugh.ogg) | JohnsonBrandEditing | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |

Atribuições também constam neste repositório. Os quatro áudios didáticos das missões não foram modificados.
