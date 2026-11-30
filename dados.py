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
    escolha("N1", "Norte", "imagens", "Fotografia ou IA? I", "Difícil",
            "Mara trouxe dois retratos de um estudo de autenticidade. Um é uma fotografia e o outro foi gerado por IA. Observe iluminação, textura e detalhes. Qual você considera sintético?",
            ["Quadro A", "Quadro B"], 0,
            "O quadro A foi gerado com Midjourney v6 (alpha_14); B é fotografia (alpha_01). O gabarito vem do registro do estudo, não de um defeito visual. Aparência não comprova origem."),
    escolha("N2", "Norte", "debate", "Alerta de incêndio", "Fácil",
            "Uma IA analisa imagens de satélite e aponta um possível incêndio. A imagem está coberta por nuvens. A equipe precisa decidir como verificar o alerta. O que fazer?",
            [
                "Cruzar o alerta com outras imagens e pedir verificação à equipe local.",
                "Usar apenas a confiança indicada pela IA para confirmar o incêndio.",
                "Esperar uma imagem sem nuvens antes de avisar a equipe local.",
                "Anunciar um incêndio confirmado e corrigir depois se necessário."
            ], 0,
            "O alerta é uma hipótese. Cruzar fontes e consultar a equipe local reduz o risco de erro sem atrasar desnecessariamente a resposta ao possível incêndio."),
    selecao("N3", "Norte", "noticias", "Notícia sobre enchentes", "Intermediária",
            "Um boletim viral anuncia que um sistema prevê toda enchente. Marque os trechos que exigem investigação adicional.",
            ["Fonte citada apenas como ‘especialistas’", "‘100% de precisão em qualquer cidade’",
             "Arquivo público informa data da medição", "‘Compartilhe antes que apaguem’"], [0, 1, 3],
            "Fonte vaga, certeza absoluta e urgência são indícios para checar. A data é um dado rastreável. Para concluir se a previsão falhou, confronte previsões com medições verificadas."),
    escolha("N4", "Norte", "debate", "Tecnologia nas escolas", "Intermediária",
            "Apresentador: como testar tutores digitais em escolas rurais com conexão instável e turmas diversas?",
            [
                "Adotar em todas as escolas e medir o número de acessos.",
                "Testar com docentes, acesso alternativo e medidas de aprendizagem.",
                "Testar só nas escolas conectadas e extrapolar os resultados.",
                "Oferecer acesso opcional e medir apenas satisfação."
            ], 1,
            "O piloto compara aprendizagem, inclui alunos com acesso limitado e mantém os professores supervisionando. Acessos e satisfação ajudam, mas medem outros aspectos."),
    selecao("ND1", "Nordeste", "captcha", "Segurança da campanha", "Fácil",
            "Painel de treinamento. Selecione todos os cartões que mostram uma antena parabólica.",
            ["antena", "cacto", "moinho", "casa", "antena", "nuvem", "moinho", "casa", "antena"],
            [0, 4, 8],
            "As antenas têm um prato inclinado. CAPTCHAs tentam distinguir humanos de sistemas automatizados. Podem falhar e precisam de alternativas acessíveis."),
    escolha("ND2", "Nordeste", "debate", "Uma previsão para a seca", "Intermediária",
            "Uma IA prevê chuva para a próxima semana, mas foi treinada com dados de cidades litorâneas. Uma comunidade do sertão precisa decidir se mantém suas reservas de água. Qual é a melhor orientação?",
            [
                "Reduzir as reservas com base na previsão mais recente.",
                "Usar a previsão litorânea se o modelo apresentar alta precisão.",
                "Descartar toda previsão por IA e usar apenas o calendário.",
                "Consultar previsões locais e manter as reservas até confirmar a chuva."
            ], 3,
            "Um modelo treinado em outra região pode errar quando as condições mudam. Dados locais e reservas de segurança ajudam a tomar uma decisão responsável."),
    escolha("ND3", "Nordeste", "social", "A promessa viral", "Fácil",
            "Uma postagem diz que um aplicativo acabará com a seca em 30 dias. A equipe encontrou apenas um teste em laboratório. O que vai para a Rede Farol?",
            [
                "Divulgar a previsão com aviso de que ainda está em análise.",
                "Informar a promessa, citando apenas o estudo de laboratório.",
                "Aguardar novos dados e apagar toda menção ao teste.",
                "Explicar o resultado do laboratório e a falta de validação em campo."
            ], 3,
            "Um teste em laboratório não comprova a eficácia em campo. Informar a origem e o limite do resultado permite avaliar a alegação antes de compartilhá-la."),
    escolha("ND4", "Nordeste", "audio", "A entrevista manipulada", "Intermediária",
            "Trecho viral: “O posto vai fechar.” Arquivo integral e ata: “O posto vai fechar por uma hora para manutenção.” O que os registros sustentam?",
            [
                "O corte retirou o prazo e alterou o sentido da fala.",
                "A coincidência de voz comprova a origem de todo o arquivo.",
                "O trecho é autêntico, logo a conclusão viral também é.",
                "A ausência do prazo prova que a voz foi recriada por IA."
            ], 0,
            "O trecho é audível no original, mas exclui a duração. O áudio e a ata sustentam o corte fora de contexto. Timbre ou pausas não demonstram clonagem."),
    selecao("S1", "Sul", "captcha", "O perfil automatizado", "Fácil",
            "O painel simula um CAPTCHA. Marque todos os cartões que mostram uma nuvem.",
            ["casa", "nuvem", "nuvem", "antena", "moinho", "cacto", "nuvem", "casa", "cacto"],
            [1, 2, 6],
            "A seleção confere com as três nuvens. Um CAPTCHA tenta distinguir usuários humanos de sistemas automatizados. A aprovação não prova que o perfil é humano."),
    escolha("S2", "Sul", "debate", "O futuro do emprego", "Difícil",
            "Apresentador: um piloto automatizou tarefas repetitivas. Como avaliar o impacto antes de ampliar o programa?",
            [
                "Medir produtividade e usar ganhos para capacitar ao fim do piloto.",
                "Medir cargos mantidos e entrevistar apenas gestores.",
                "Medir produtividade, salários, transições e revisar o piloto com formação.",
                "Medir novos empregos e comparar apenas empresas que aderiram."
            ], 2,
            "Produtividade, salários e transições mostram efeitos diferentes. Medir durante o piloto permite ajustar a formação e identificar efeitos ocultos pela média."),
    escolha("S3", "Sul", "imagens", "Fotografia ou IA? II", "Difícil",
            "A equipe faz uma segunda rodada de treinamento com cenas ao ar livre. Ambas parecem registros fotográficos. Qual imagem foi gerada por IA?",
            ["Quadro A", "Quadro B"], 1,
            "B foi gerado com Midjourney v6 (alpha_12); A é fotografia (alpha_03). Mesmo uma imagem com iluminação convincente pode ser sintética. Verifique a fonte e os arquivos originais."),
    escolha("S4", "Sul", "chat", "O número inventado", "Fácil",
            "A equipe pediu à IA um resumo de um teste com 100 alunos. Confira o relatório e a resposta do Eco abaixo. O que deve entrar no comunicado?",
            [
                "Dizer que 90 alunos melhoraram, conforme o Eco.",
                "Divulgar uma média entre os dois números.",
                "Informar que 60 alunos melhoraram, conforme o relatório.",
                "Divulgar 90 alunos como uma estimativa."
            ], 2,
            "O relatório registra 60 alunos, não 90. A IA inventou um número. Use a fonte original: 60 de 100 alunos melhoraram. Uma resposta convincente pode estar errada."),
    escolha("S5", "Sul", "social", "Comunicado à população", "Intermediária",
            "O perfil da campanha publicou o horário errado de um encontro. O erro já circula em capturas. O que publicar na Rede Farol?",
            [
                "Apagar o post e avisar o novo horário só a quem perguntar.",
                "Corrigir a publicação original e divulgar uma correção pública.",
                "Editar o post e manter a data original sem aviso.",
                "Publicar o horário certo sem esclarecer qual versão foi corrigida."
            ], 1,
            "Corrigir no mesmo canal e identificar a alteração ajuda quem leu ou compartilhou a versão anterior. A postagem original também deve indicar o dado atualizado."),
    escolha("SE1", "Sudeste", "imagens", "Fotografia ou IA? III", "Difícil",
            "No laboratório de mídia, compare dois registros de pessoas. Uma cena foi sintetizada por IA. Qual é sua hipótese? A procedência será revelada após confirmar.",
            ["Quadro A", "Quadro B"], 0,
            "A foi gerado com Midjourney v6 e aprimorado com Magnific AI (alpha_02); B é fotografia (alpha_07). O estudo documenta a origem. Não atribua certeza apenas à aparência."),
    escolha("SE2", "Sudeste", "audio", "O áudio vazado", "Difícil",
            "Vazamento: “O relatório está pronto.” Mesma frase no ensaio. O arquivo viral veio sem origem verificável. Qual conclusão a equipe pode divulgar?",
            [
                "A frase igual comprova que ambas vêm da mesma gravação.",
                "A diferença de qualidade permite concluir que houve clonagem.",
                "A falta de metadados basta para declarar a gravação falsa.",
                "A frase coincide, mas a origem do arquivo segue sem confirmação."
            ], 3,
            "Uma frase igual pode aparecer em tomadas diferentes. Procure a cadeia de origem, o original integral e confirmação independente. Ruído e entonação isolados não são prova."),
    selecao("SE3", "Sudeste", "noticias", "Pesquisa eleitoral suspeita", "Difícil",
            "Uma manchete afirma representar toda a cidade. Selecione as informações que enfraquecem a conclusão ou pedem apuração.",
            ["Respostas vieram só de seguidores do perfil", "Data do formulário aparece no arquivo",
             "Manchete cita 900 respostas; tabela informa 90", "Os valores estão expressos em porcentagem"],
            [0, 2],
            "A amostra de seguidores limita a generalização. A discrepância entre 900 e 90 exige conferência da base. Esses indícios não demonstram, por si, fraude eleitoral."),
    escolha("SE4", "Sudeste", "social", "Dados pessoais de cidadãos", "Intermediária",
            "Há nomes, telefones e bairros num cadastro de evento. A Rede Farol pede um balanço regional. Que texto você publica?",
            [
                "Publicar totais por bairro, mesmo com um único participante.",
                "Divulgar totais agregados e suprimir grupos que identifiquem alguém.",
                "Remover telefones e manter nomes abreviados e bairros.",
                "Divulgar registros sem nomes, mantendo telefone parcial."
            ], 1,
            "Divulgue apenas os dados necessários. Agregar e evitar grupos pequenos reduz a reidentificação. Remover um único campo pode deixar outros identificadores expostos."),
    escolha("SE5", "Sudeste", "chat", "O chatbot do governo", "Intermediária",
            "Edital fictício: inscrição gratuita. Documento com foto exigido apenas após seleção. Eco respondeu: ‘Pague e anexe a identidade para se inscrever.’ Qual correção confere?",
            [
                "Inscrição gratuita, com documento exigido imediatamente.",
                "Cobrar taxa só após seleção e conferir o documento depois.",
                "Inscrição gratuita; documento exigido apenas após seleção.",
                "Inscrição gratuita e documento opcional mesmo após seleção."
            ], 2,
            "A resposta original errou a taxa e a etapa de identificação. O edital é a referência para os dois pontos. Não envie dados ou pague com base no chatbot."),
    escolha("CO1", "Centro-Oeste", "debate", "Alerta na plantação", "Difícil",
            "Uma IA alerta que uma plantação está doente. A mesma ferramenta confundiu sombras com doenças em testes anteriores. O produtor precisa agir. Qual decisão reduz o risco de prejuízo?",
            [
                "Aplicar o tratamento em toda a área indicada pela IA.",
                "Repetir a análise na mesma ferramenta e seguir o resultado.",
                "Inspecionar uma amostra das plantas antes de decidir o tratamento.",
                "Esperar novos alertas antes de verificar a plantação."
            ], 2,
            "A inspeção de uma amostra permite verificar se o alerta corresponde a uma doença real. Repetir a mesma IA pode repetir o erro. Tratar sem confirmação pode desperdiçar recursos."),
    selecao("CO2", "Centro-Oeste", "noticias", "O gráfico impossível", "Difícil",
            "Relatório: março registrou 40 alertas e abril 60. Marque os elementos que contradizem esses números ou precisam de confirmação.",
            ["Barra de março tem o dobro da altura da barra de abril, com eixo linear desde zero",
             "A legenda identifica os meses", "Chamada afirma ‘abril teve 50% menos alertas’",
             "Rodapé informa que a unidade é ‘alertas’"], [0, 2],
            "Sessenta representa 50% a mais em relação a quarenta. Com escala linear iniciada em zero, abril deveria ter barra maior. A inconsistência é verificável, a intenção do autor exige apuração."),
    escolha("CO3", "Centro-Oeste", "chat", "Proposta de governo inventada", "Fácil",
            "Ata assinada: piloto de transporte em dois bairros. O chatbot Eco cita ‘toda a cidade a partir de amanhã’. Qual versão deve entrar na nota?",
            [
                "A ata registra apenas um piloto em dois bairros.",
                "Anunciar piloto em dois bairros a partir de amanhã.",
                "Anunciar previsão de expansão, atribuindo-a à ata.",
                "Anunciar piloto em toda a cidade, sem data definida."
            ], 0,
            "Os dois bairros aparecem na ata. Prazo e cobertura ampla foram inventados. Trate respostas do chatbot como rascunhos a conferir em documentos."),
    escolha("CO4", "Centro-Oeste", "social", "Comunicado oficial", "Fácil",
            "Circula uma nota falsa usando o selo da campanha. Você tem o endereço do boletim verdadeiro. O que publica na Rede Farol?",
            [
                "Repostar a nota inteira e corrigir apenas na legenda.",
                "Indicar o boletim, sem mencionar a informação incorreta.",
                "Divulgar o boletim e pedir que seguidores decidam qual nota vale.",
                "Identificar a nota falsa, resumir a correção e apontar o boletim."
            ], 3,
            "A correção explícita dá contexto a quem viu a nota. O boletim permite verificação independente. Evite republicar a peça falsa de modo que volte a circular sem aviso."),
    escolha("CO5", "Centro-Oeste", "debate", "Privacidade e segurança", "Intermediária",
            "Apresentador: um serviço público usa IA para triar pedidos. Como tratar dados sensíveis e contestação?",
            [
                "Criptografar os dados e mantê-los indefinidamente para auditorias.",
                "Minimizar dados, limitar acesso e prazo, e oferecer revisão humana.",
                "Anonimizar relatórios e deixar o fornecedor decidir a retenção.",
                "Limitar acesso e prazo, mas aceitar só contestação automática."
            ], 1,
            "Minimização, acesso restrito e descarte reduzem exposição. Revisão humana dá caminho para contestar resultados. Criptografia resolve apenas parte do problema."),
    escolha("CO6", "Centro-Oeste", "debate", "O grande debate final", "Difícil",
            "Apresentador: incidentes chegaram de várias regiões. Que condição deve guiar a expansão de IA em serviços públicos?",
            [
                "Usar pilotos auditáveis, metas públicas, revisão humana e critérios de pausa.",
                "Expandir após auditoria inicial e revisar quando houver denúncias.",
                "Expandir com métricas de velocidade e avaliação anual do fornecedor.",
                "Usar metas de precisão e revisão humana, sem critérios de interrupção."
            ], 0,
            "Pilotos auditáveis combinam evidências, transparência e responsabilidade contínua. Limites para interromper e revisão humana dão meios de reagir a falhas."),
]

POR_ID = {}
for missao in MISSOES:
    POR_ID[missao["id"]] = missao

POR_ID["S4"]["fala_eco"] = "90 alunos melhoraram."
POR_ID["S4"]["fonte_chat"] = "60 de 100 alunos melhoraram."
POR_ID["SE5"]["fonte_chat"] = "Inscrição gratuita; RG após seleção."
POR_ID["CO3"]["fonte_chat"] = "Piloto em dois bairros."
POR_ID["SE5"]["fala_eco"] = "Eco: pague e envie RG."
POR_ID["CO3"]["fala_eco"] = "Eco: toda a cidade."

POR_ID["N1"]["imagens"] = ["n1_a.jpg", "n1_b.jpg"]
POR_ID["S3"]["imagens"] = ["s3_a.jpg", "s3_b.jpg"]
POR_ID["SE1"]["imagens"] = ["se1_a.jpg", "se1_b.jpg"]

POR_ID["ND4"]["audios"] = ["nd4_trecho.ogg", "nd4_integra.ogg"]
POR_ID["SE2"]["audios"] = ["se2_vazamento.ogg", "se2_ensaio.ogg"]
POR_ID["ND4"]["rotulos_audio"] = ["Trecho viral", "Arquivo integral"]
POR_ID["SE2"]["rotulos_audio"] = ["Vazamento", "Ensaio"]

POR_ID["ND3"]["reacoes"] = ["Lia: A previsão ainda parece uma promessa.","Beto: Onde está a validação no campo?","Lia: O que o teste mostrou?","Lia: Agora entendi os limites do teste."]
POR_ID["S5"]["reacoes"] = ["Beto: Minha captura ainda tem o horário antigo.","Lia: Encontrei a correção e o horário novo.","Beto: Não vi que o post mudou.","Lia: Qual é a versão válida?"]
POR_ID["SE4"]["reacoes"] = ["Lia: Meu bairro teve apenas uma pessoa.","Beto: Vejo os totais sem expor o cadastro.","Lia: Meu nome abreviado ainda identifica.","Beto: O telefone parcial pode identificar."]
POR_ID["CO4"]["reacoes"] = ["Beto: Recebi a imagem sem a legenda.","Lia: Ainda fiquei em dúvida sobre a nota.","Beto: Qual documento está correto?","Beto: Conferi o boletim e a correção."]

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
    "S4": ("FONTE", "Relatório do teste com alunos"),
    "SE5": ("FONTE", "Edital do programa fictício"),
    "CO3": ("FONTE", "Ata do piloto de transporte"),
}
