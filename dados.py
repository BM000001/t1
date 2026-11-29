"""Banco autoral de situações fictícias. Os índices de resposta começam em 0."""

def escolha(id, territorio, tipo, titulo, dificuldade, contexto, opcoes, correta, feedback):
    return {
        "id": id, "territorio": territorio, "tipo": tipo, "titulo": titulo,
        "dificuldade": dificuldade, "contexto": contexto, "opcoes": opcoes,
        "correta": correta, "feedback": feedback, "validacao": "unica",
    }


def selecao(id, territorio, tipo, titulo, dificuldade, contexto, elementos, correta, feedback):
    return {
        "id": id, "territorio": territorio, "tipo": tipo, "titulo": titulo,
        "dificuldade": dificuldade, "contexto": contexto, "elementos": elementos,
        "correta": correta, "feedback": feedback, "validacao": "multipla",
    }


def recursos(id, territorio, titulo, dificuldade, contexto, requisitos, feedback):
    return {
        "id": id, "territorio": territorio, "tipo": "recursos", "titulo": titulo,
        "dificuldade": dificuldade, "contexto": contexto, "requisitos": requisitos,
        "feedback": feedback, "validacao": "numerica",
    }


MISSOES = [
    escolha("N1", "Norte", "imagens", "O vídeo da Amazônia", "Fácil",
            "Uma cena circula como registro de um fenômeno sobre o rio. O diário de edição informa que pontos luminosos foram acrescentados depois. Compare os quadros: qual mostra a versão alterada?",
            ["Quadro A", "Quadro B"], 0,
            "A contém pontos luminosos acrescentados à ilustração-base B. O diário de edição sustenta a identificação. Ambas são ilustrações, não fotos; aparência sozinha não comprova geração por IA."),
    recursos("N2", "Norte", "Proteção das florestas", "Fácil",
             "Planeje um piloto de alertas das florestas com monitoramento humano e testes antes de divulgar alertas.",
             [20, 20, 10, 20],
             "A infraestrutura coleta sinais, a capacitação ajuda a interpretá-los, a proteção reduz exposição e a auditoria verifica alertas. Respeite também os tetos por categoria. Exemplo válido: 50 / 20 / 10 / 20."),
    selecao("N3", "Norte", "noticias", "Notícia sobre enchentes", "Intermediária",
            "Um boletim viral anuncia que um sistema prevê toda enchente. Marque os trechos que exigem investigação adicional.",
            ["Fonte citada apenas como ‘especialistas’", "‘100% de precisão em qualquer cidade’",
             "Arquivo público informa data da medição", "‘Compartilhe antes que apaguem’"], [0, 1, 3],
            "Fonte vaga, certeza absoluta e urgência são indícios para checar. A data é um dado rastreável. Para concluir se a previsão falhou, confronte previsões com medições verificadas."),
    escolha("N4", "Norte", "debate", "Tecnologia nas escolas", "Intermediária",
            "Apresentador: como testar tutores digitais em escolas rurais com conexão instável e turmas diversas?",
            ["Distribuir uma única ferramenta e medir acessos mensais.",
             "Testar em poucas turmas, com docentes, acesso alternativo e medidas de aprendizagem.",
             "Oferecer uso opcional e medir apenas a satisfação de quem respondeu."], 1,
            "O piloto compara aprendizagem, inclui alunos com acesso limitado e mantém os professores supervisionando. Acessos e satisfação ajudam, mas medem outros aspectos."),
    selecao("ND1", "Nordeste", "captcha", "Segurança da campanha", "Fácil",
            "Painel de treinamento. Selecione todos os cartões que mostram uma antena parabólica.",
            ["antena", "cacto", "moinho", "casa", "antena", "nuvem", "moinho", "casa", "antena"],
            [0, 4, 8],
            "As antenas têm um prato inclinado. CAPTCHAs tentam distinguir humanos de sistemas automatizados. Podem falhar e precisam de alternativas acessíveis."),
    recursos("ND2", "Nordeste", "IA no combate à seca", "Intermediária",
             "O observatório testa previsões de seca. Financie estações, técnicos, proteção das coordenadas das famílias e avaliação.",
             [30, 20, 10, 20],
             "Sem estações e técnicos, os dados ficam incompletos. Proteção e auditoria ajudam a verificar o uso das coordenadas e a qualidade das previsões. Os tetos evitam concentrar demais os créditos. Exemplo: 30 / 40 / 10 / 20."),
    escolha("ND3", "Nordeste", "social", "A promessa viral", "Fácil",
            "Uma postagem diz que um aplicativo acabará com a seca em 30 dias. A equipe encontrou apenas um teste em laboratório. O que vai para a Rede Farol?",
            ["Compartilhar a previsão com a marca ‘em análise’.",
             "Dizer que o aplicativo já tem eficácia comprovada.",
             "Informar o alcance do teste e explicar que ainda faltam resultados no campo."], 2,
            "Um teste em laboratório não comprova a eficácia em campo. Informar a origem e o limite do resultado permite avaliar a alegação antes de compartilhá-la."),
    escolha("ND4", "Nordeste", "audio", "A entrevista manipulada", "Intermediária",
            "Trecho viral: “O posto vai fechar.” Arquivo integral e ata: “O posto vai fechar por uma hora para manutenção.” O que os registros sustentam?",
            ["O corte retirou o prazo e mudou o sentido da fala.",
             "A diferença prova que a voz inteira foi clonada.",
             "A ata registra o fechamento definitivo do posto."], 0,
            "O trecho é audível no original, mas exclui a duração. O áudio e a ata sustentam o corte fora de contexto. Timbre ou pausas não demonstram clonagem."),
    selecao("S1", "Sul", "captcha", "O perfil automatizado", "Fácil",
            "O painel simula um CAPTCHA. Marque todos os cartões que mostram uma nuvem.",
            ["casa", "nuvem", "nuvem", "antena", "moinho", "cacto", "nuvem", "casa", "cacto"],
            [1, 2, 6],
            "A seleção confere com as três nuvens. Um CAPTCHA tenta distinguir usuários humanos de sistemas automatizados. A aprovação não prova que o perfil é humano."),
    escolha("S2", "Sul", "debate", "O futuro do emprego", "Difícil",
            "Apresentador: um piloto automatizou tarefas repetitivas. Como avaliar o impacto antes de ampliar o programa?",
            ["Acompanhar produtividade, usar ganhos para treinamento e avaliar só ao fim.",
             "Medir apenas quantos cargos foram mantidos no primeiro mês.",
             "Medir produtividade, salários e transições de função, com formação e revisão durante o piloto."], 2,
            "Produtividade, salários e transições mostram efeitos diferentes. Medir durante o piloto permite ajustar a formação e identificar efeitos ocultos pela média."),
    escolha("S3", "Sul", "imagens", "A fábrica do futuro", "Intermediária",
            "Uma fábrica divulga uma imagem como registro da linha atual. O inventário informa que um braço robótico foi acrescentado para ilustrar uma proposta. Qual quadro mostra a edição?",
            ["Quadro A", "Quadro B"], 1,
            "B adiciona o braço robótico ao cenário-base. O inventário identifica a edição. Um detalhe visual pode motivar uma checagem, mas não revela sozinho como a imagem foi feita."),
    escolha("S4", "Sul", "chat", "Resposta inventada", "Fácil",
            "Manual municipal fictício: atendimento de terça a sexta. O assistente Eco respondeu: ‘Atende de segunda a sexta, conforme o manual.’ Como corrigir?",
            ["Trocar por ‘terça a sexta’ e citar o manual.",
             "Trocar por ‘terça a sábado’ para cobrir o fim de semana.",
             "Manter a resposta e remover a referência."], 0,
            "O manual sustenta terça a sexta. Um chatbot pode apresentar uma afirmação falsa com uma referência convincente. Confira o conteúdo na fonte."),
    escolha("S5", "Sul", "social", "Comunicado à população", "Intermediária",
            "O perfil da campanha publicou o horário errado de um encontro. O erro já circula em capturas. O que publicar na Rede Farol?",
            ["Apagar o post e avisar apenas às pessoas que perguntarem.",
             "Publicar correção com horário certo e atualizar a postagem original.",
             "Alterar somente a postagem original e aguardar."], 1,
            "Corrigir no mesmo canal e identificar a alteração ajuda quem leu ou compartilhou a versão anterior. A postagem original também deve indicar o dado atualizado."),
    escolha("SE1", "Sudeste", "imagens", "A fotografia da inauguração", "Intermediária",
            "Duas cenas da praça circulam como registros de uma inauguração. O diário de produção informa que pessoas foram inseridas em uma delas. Qual quadro corresponde à simulação?",
            ["Quadro A", "Quadro B"], 0,
            "A contém pessoas inseridas na ilustração. Nenhuma das duas é fotografia do evento. A procedência permite explicar por que a composição não comprova presença de público."),
    escolha("SE2", "Sudeste", "audio", "O áudio vazado", "Difícil",
            "Vazamento: “O relatório está pronto.” Mesma frase no ensaio. O arquivo viral veio sem origem verificável. Qual conclusão a equipe pode divulgar?",
            ["A frase igual comprova que esta é a gravação do ensaio.",
             "A qualidade diferente demonstra clonagem da voz.",
             "A frase coincide, mas a origem do arquivo viral segue sem confirmação."], 2,
            "Uma frase igual pode aparecer em tomadas diferentes. Procure a cadeia de origem, o original integral e confirmação independente. Ruído e entonação isolados não são prova."),
    selecao("SE3", "Sudeste", "noticias", "Pesquisa eleitoral suspeita", "Difícil",
            "Uma manchete afirma representar toda a cidade. Selecione as informações que enfraquecem a conclusão ou pedem apuração.",
            ["Respostas vieram só de seguidores do perfil", "Data do formulário aparece no arquivo",
             "Manchete cita 900 respostas; tabela informa 90", "Os valores estão expressos em porcentagem"],
            [0, 2],
            "A amostra de seguidores limita a generalização. A discrepância entre 900 e 90 exige conferência da base. Esses indícios não demonstram, por si, fraude eleitoral."),
    escolha("SE4", "Sudeste", "social", "Dados pessoais de cidadãos", "Intermediária",
            "Há nomes, telefones e bairros num cadastro de evento. A Rede Farol pede um balanço regional. Que texto você publica?",
            ["Publicar a planilha com nomes abreviados, mantendo telefones.",
             "Divulgar totais agregados, suprimindo grupos que permitam identificar alguém.",
             "Mostrar registros sem telefone, mantendo nomes e bairros."], 1,
            "Divulgue apenas os dados necessários. Agregar e evitar grupos pequenos reduz a reidentificação. Remover um único campo pode deixar outros identificadores expostos."),
    escolha("SE5", "Sudeste", "chat", "O chatbot do governo", "Intermediária",
            "Edital fictício: inscrição gratuita. Documento com foto exigido apenas após seleção. Eco respondeu: ‘Pague e anexe a identidade para se inscrever.’ Qual correção confere?",
            ["Pagar na inscrição e apresentar documento depois.",
             "Inscrição gratuita, com documento exigido de imediato.",
             "Inscrição gratuita, com documento exigido apenas após a seleção."], 2,
            "A resposta original errou a taxa e a etapa de identificação. O edital é a referência para os dois pontos. Não envie dados ou pague com base no chatbot."),
    recursos("CO1", "Centro-Oeste", "Tecnologia na agricultura", "Difícil",
             "Teste sensores e previsões em propriedades diversas. Reserve verba para inspeção da qualidade e proteção dos dados dos produtores.",
             [20, 20, 20, 30],
             "Os mínimos mantêm coleta, interpretação, proteção e verificação independentes. Exemplo válido: 20 / 20 / 20 / 40. Sobram só dez créditos acima dos mínimos. Confira os tetos antes de confirmar."),
    selecao("CO2", "Centro-Oeste", "noticias", "O gráfico impossível", "Difícil",
            "Relatório: março registrou 40 alertas e abril 60. Marque os elementos que contradizem esses números ou precisam de confirmação.",
            ["Barra de março tem o dobro da altura da barra de abril, com eixo linear desde zero",
             "A legenda identifica os meses", "Chamada afirma ‘abril teve 50% menos alertas’",
             "Rodapé informa que a unidade é ‘alertas’"], [0, 2],
            "Sessenta representa 50% a mais em relação a quarenta. Com escala linear iniciada em zero, abril deveria ter barra maior. A inconsistência é verificável, a intenção do autor exige apuração."),
    escolha("CO3", "Centro-Oeste", "chat", "Proposta de governo inventada", "Fácil",
            "Ata assinada: piloto de transporte em dois bairros. O chatbot Eco cita ‘toda a cidade a partir de amanhã’. Qual versão deve entrar na nota?",
            ["A ata registra apenas um piloto em dois bairros.",
             "A cidade toda participará, mas sem data definida.",
             "O piloto começa amanhã e depois será ampliado."], 0,
            "Os dois bairros aparecem na ata. Prazo e cobertura ampla foram inventados. Trate respostas do chatbot como rascunhos a conferir em documentos."),
    escolha("CO4", "Centro-Oeste", "social", "Comunicado oficial", "Fácil",
            "Circula uma nota falsa usando o selo da campanha. Você tem o endereço do boletim verdadeiro. O que publica na Rede Farol?",
            ["Repostar a nota falsa inteira sem um aviso no próprio material.",
             "Orientar a conferir o boletim oficial, sem mencionar a nota falsa.",
             "Identificar a nota como falsa, linkar o boletim verdadeiro e resumir a correção."], 2,
            "A correção explícita dá contexto a quem viu a nota. O boletim permite verificação independente. Evite republicar a peça falsa de modo que volte a circular sem aviso."),
    escolha("CO5", "Centro-Oeste", "debate", "Privacidade e segurança", "Intermediária",
            "Apresentador: um serviço público usa IA para triar pedidos. Como tratar dados sensíveis e contestação?",
            ["Manter todo dado criptografado por prazo indefinido para auditoria.",
             "Coletar o necessário, limitar acesso e prazo, e oferecer revisão humana.",
             "Deixar o fornecedor definir sozinho prazo e acesso, com aviso aos usuários."], 1,
            "Minimização, acesso restrito e descarte reduzem exposição. Revisão humana dá caminho para contestar resultados. Criptografia resolve apenas parte do problema."),
    escolha("CO6", "Centro-Oeste", "debate", "O grande debate final", "Difícil",
            "Apresentador: incidentes chegaram de várias regiões. Que condição deve guiar a expansão de IA em serviços públicos?",
            ["Usar pilotos auditáveis, metas públicas, supervisão humana e critérios para interromper.",
             "Ampliar após uma auditoria inicial e revisar só quando houver denúncia.",
             "Ampliar com métricas públicas de velocidade e pedir avaliação anual do fornecedor."], 0,
            "Pilotos auditáveis combinam evidências, transparência e responsabilidade contínua. Limites para interromper e revisão humana dão meios de reagir a falhas."),
]

POR_ID = {}
for missao in MISSOES:
    POR_ID[missao["id"]] = missao

POR_ID["S4"]["fala_eco"] = "Eco: segunda a sexta."
POR_ID["SE5"]["fala_eco"] = "Eco: pague e envie RG."
POR_ID["CO3"]["fala_eco"] = "Eco: toda a cidade."

POR_ID["N2"]["limites"] = [50, 30, 30, 40]
POR_ID["ND2"]["limites"] = [50, 40, 20, 30]
POR_ID["CO1"]["limites"] = [40, 30, 30, 40]

POR_ID["N1"]["imagens"] = ["amazonia_editada.png", "amazonia_base.png"]
POR_ID["S3"]["imagens"] = ["fabrica_base.png", "fabrica_editada.png"]
POR_ID["SE1"]["imagens"] = ["praca_editada.png", "praca_base.png"]

POR_ID["ND4"]["audios"] = ["nd4_trecho.ogg", "nd4_integra.ogg"]
POR_ID["SE2"]["audios"] = ["se2_vazamento.ogg", "se2_ensaio.ogg"]
POR_ID["ND4"]["rotulos_audio"] = ["Trecho viral", "Arquivo integral"]
POR_ID["SE2"]["rotulos_audio"] = ["Vazamento", "Ensaio"]

POR_ID["ND3"]["reacoes"] = ["Lia: Ainda não sei se já foi testado no campo.",
                            "Beto: Onde encontro o estudo de campo?",
                            "Lia: Agora entendi o que o teste mostrou."]
POR_ID["S5"]["reacoes"] = ["Beto: Minha captura ainda mostra o horário antigo.",
                           "Lia: Encontrei a correção e o novo horário.",
                           "Beto: Qual das duas versões é a atual?"]
POR_ID["SE4"]["reacoes"] = ["Lia: Meu telefone ainda aparece.",
                            "Beto: Consigo ler os totais sem expor o cadastro.",
                            "Lia: Meu nome e bairro ficaram públicos."]
POR_ID["CO4"]["reacoes"] = ["Beto: Recebi a imagem de novo, sem o contexto.",
                            "Lia: Fiquei na dúvida sobre a nota que circulou.",
                            "Beto: Conferi o boletim e encaminhei a correção."]

AMBIENTES = {
    "imagens": "Laboratório de imagem", "recursos": "Sala de planejamento",
    "noticias": "Central de investigação", "debate": "Estúdio Aurora",
    "captcha": "Painel de segurança", "social": "Rede Farol",
    "audio": "Arquivo sonoro", "chat": "Assistente Eco",
}

QUADROS_DIALOGO = {
    "ND3": ("EM CIRCULAÇÃO", "“Fim da seca em 30 dias”"),
    "S5": ("POST ORIGINAL", "Horário publicado incorretamente"),
    "SE4": ("BALANÇO DO EVENTO", "Rascunho com dados de presença"),
    "CO4": ("BOLETIM DA EQUIPE", "Uma nota falsa usa o selo da campanha"),
    "S4": ("FONTE", "Manual de atendimento municipal"),
    "SE5": ("FONTE", "Edital do programa fictício"),
    "CO3": ("FONTE", "Ata do piloto de transporte"),
}
