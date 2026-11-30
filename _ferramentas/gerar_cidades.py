#!/usr/bin/env python3
# AVISO DE PROVENIÊNCIA — Gerado no ambiente da Prime Holding.
# Modelo: Claude Opus 5.5 (claude-opus-5-5)
# Solicitante: 1.home.automation.technology@gmail.com
# Este aviso é obrigatório e não deve ser removido.
"""Gera as páginas de SEO local: /automacao-residencial-<cidade>/index.html
e as páginas por serviço: /<serviço>/index.html (lista SERVICOS).

Uso (na raiz do site):  python3 _ferramentas/gerar_cidades.py
Para mudar um texto, edite CIDADES abaixo e rode de novo. Não edite os HTML gerados à mão.
Também regenera o sitemap.xml.
"""
import html
import json
import os
from datetime import date
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.homeautotech.com.br"
ZAP = "5531995012927"

CIDADES = [
    {
        "slug": "lagoa-santa",
        "nome": "Lagoa Santa",
        "titulo": "Automação Residencial em Lagoa Santa | Home Automation Technology",
        "descricao": "Automação residencial em Lagoa Santa/MG: iluminação, câmeras, portão, piscina, cortinas e som no celular ou pela voz. Empresa local, com projeto, instalação e suporte.",
        "selo": "Nossa casa é aqui",
        "h1": 'Automação residencial em <span class="grad">Lagoa Santa</span>',
        "sub": "Somos de Lagoa Santa. Projetamos, instalamos e damos suporte à sua casa inteligente sem você depender de técnico de fora.",
        "intro": [
            "Lagoa Santa é onde a Home Automation Technology nasceu e onde fica a maior parte das casas que automatizamos. Boa parte delas está em condomínios horizontais, com quintal, piscina e área externa grande. É justamente onde a automação mais aparece no dia a dia.",
            "Aqui fazemos de tudo: luzes que acendem sozinhas ao anoitecer, bomba e iluminação da piscina pelo celular, câmeras no perímetro com aviso no celular, portão que abre quando você chega e persianas que fecham no sol da tarde. Também levamos o Sentinel para portarias de condomínio.",
        ],
        "destaques": [
            ("geo-alt", "Atendimento local", "Visita técnica e suporte presencial sem custo de deslocamento longo."),
            ("water", "Piscina e área externa", "Bomba, aquecimento e iluminação da piscina em horários ou por voz."),
            ("shield-check", "Condomínios", "Projetos em casas de condomínio e o Sentinel para portarias."),
        ],
        "depoimentos": [
            ("Contratar a Home Automation Technology foi a melhor decisão para a nossa casa. O nível de conforto e praticidade que ganhamos no dia a dia é surreal. A equipe foi extremamente profissional e atenciosa, desde o planejamento até a instalação final. Recomendo de olhos fechados!", "Hélio Ferreira", "Condomínio Estâncias da Serra, Lagoa Santa"),
            ("A melhor empresa de automação residencial 👏🏻👏🏻👏🏻 Recomendo de olhos fechados!", "Rute Ester", "Avaliação no Google · Lagoa Santa"),
            ("Muito, muito bom o seu trabalho. Recomendo a todos.", "Elaine Gonçalves", "Avaliação no Google · Lagoa Santa"),
            ("Empresa séria e eficiente, trabalho de qualidade e profissionais qualificados. Super indico.", "Freitas", "Avaliação no Google · Lagoa Santa"),
            ("Parabéns, excelente profissional! Sério, responsável e inovador!", "Davidson Coelho", "Avaliação no Google · Lagoa Santa"),
            ("Profissional super competente, honesto e com opções de produtos. Super indico.", "Flavio Rabelo", "Avaliação no Google · Lagoa Santa"),
        ],
        "faq": [
            ("Vocês atendem todos os bairros de Lagoa Santa?", "Sim. Atendemos Lagoa Santa inteira, inclusive os condomínios fechados. Mande sua localização no WhatsApp e agendamos a visita."),
            ("Dá para automatizar a piscina?", "Sim. Ligamos a bomba, o aquecedor e a iluminação da piscina ao aplicativo, com horários automáticos e controle por voz."),
            ("Vocês fazem automação para a portaria do condomínio?", "Sim. O Sentinel é o nosso sistema para portarias e acessos de condomínio. Fale com a gente para uma apresentação ao síndico."),
        ],
    },
    {
        "slug": "pedro-leopoldo",
        "nome": "Pedro Leopoldo",
        "titulo": "Automação Residencial em Pedro Leopoldo | Home Automation Technology",
        "descricao": "Automação residencial em Pedro Leopoldo/MG: luzes, câmeras com acesso remoto, portão, clima e som no celular. Projeto, instalação e pós-venda de quem está na cidade vizinha.",
        "selo": "Pertinho de você",
        "h1": 'Automação residencial em <span class="grad">Pedro Leopoldo</span>',
        "sub": "Somos da cidade vizinha, Lagoa Santa. Por isso chegamos rápido para a visita técnica, a instalação e o pós-venda.",
        "intro": [
            "Pedro Leopoldo tem muita casa com terreno grande, sítio e chácara. Nessas casas, o que mais pedem é ver tudo de longe: câmeras com acesso pelo celular, portão automático e luzes externas que acendem sozinhas.",
            "Montamos o projeto a partir do que você já tem. Câmeras, interruptores, ar-condicionado e Alexa de marcas diferentes passam a funcionar juntos em um único aplicativo. E, se a internet cair, a casa continua funcionando.",
        ],
        "destaques": [
            ("camera-video", "Câmeras com acesso remoto", "Veja a casa, o sítio ou a chácara pelo celular, de onde estiver."),
            ("door-open", "Portão e acesso", "Portão pelo app, fechadura digital e aviso quando alguém chega."),
            ("headset", "Pós-venda de verdade", "Suporte rápido de quem está na cidade vizinha."),
        ],
        "depoimentos": [
            ("Desde o primeiro contato, o atendimento foi impecável. A equipe entendeu exatamente o que eu queria e superou todas as minhas expectativas. O pós-venda também é excelente, sempre dispostos a ajudar. Serviço de primeira qualidade!", "Gilberto B.", "Pedro Leopoldo"),
            ("Trabalho impecável, vale muito a pena contratar a Home Automation.", "Elisangela Barboza", "Avaliação no Google · Pedro Leopoldo"),
            ("Atendimento nota mil: atencioso, tranquilo e super eficiente. Super recomendo.", "Joben Marques", "Avaliação no Google · Pedro Leopoldo"),
            ("Trabalho de qualidade e excelência.", "Rogerio Barbosa Ferreira", "Avaliação no Google · Pedro Leopoldo"),
            ("Com certeza o melhor 👏🏻👏🏻", "Fernanda", "Avaliação no Google · Pedro Leopoldo"),
            ("Melhor serviço, qualidade, pontualidade, tudo de bom! Obrigada pelo ótimo serviço, Home Automation.", "Patrícia Pires", "Avaliação no Google · Pedro Leopoldo"),
            ("Atendimento ao cliente excelente. Serviço impecável.", "Lourdes Barbosa", "Avaliação no Google · Pedro Leopoldo"),
        ],
        "faq": [
            ("Vocês atendem Pedro Leopoldo e a zona rural?", "Sim. Atendemos a cidade e também sítios e chácaras da região. Mande a localização no WhatsApp para combinarmos a visita."),
            ("Dá para ver as câmeras do sítio pelo celular?", "Dá. Se o local tiver internet (fibra, rádio ou 4G), as câmeras ficam no aplicativo e avisam você quando detectam movimento."),
            ("Preciso trocar tudo o que já tenho?", "Não. Aproveitamos câmeras e aparelhos que já funcionam e integramos tudo em um só aplicativo. Os interruptores normalmente viram interruptores touch inteligentes, instalados no mesmo lugar."),
        ],
    },
    {
        "slug": "vespasiano",
        "nome": "Vespasiano",
        "titulo": "Automação Residencial em Vespasiano | Home Automation Technology",
        "descricao": "Automação residencial em Vespasiano/MG para casas e apartamentos: luzes, fechadura digital, câmeras, clima e Wi-Fi sem quebrar parede. Projeto e instalação sob medida.",
        "selo": "Casas e apartamentos",
        "h1": 'Automação residencial em <span class="grad">Vespasiano</span>',
        "sub": "Casa nova, apartamento ou casa pronta: deixamos tudo inteligente sem quebra-quebra, com um aplicativo só.",
        "intro": [
            "Vespasiano cresce rápido, com muitos condomínios e apartamentos novos. Para quem está mudando, é o melhor momento de automatizar: dá para planejar a casa inteira de uma vez, antes de os móveis chegarem.",
            "Quem já mora no imóvel também pode automatizar sem obra. Trocamos os interruptores por modelos touch inteligentes no mesmo lugar, sem mexer na parede, e instalamos fechadura digital no lugar da comum e Wi-Fi em malha para o sinal chegar em todos os cômodos.",
        ],
        "destaques": [
            ("building", "Ideal para apartamento", "Automação sem quebrar parede e sem mexer na fachada."),
            ("key", "Fechadura digital", "Entre com senha, digital ou celular, e libere visitas de longe."),
            ("wifi", "Wi-Fi em toda a casa", "Rede em malha para câmeras e aparelhos nunca ficarem sem sinal."),
        ],
        "depoimentos": [
            ("O serviço foi executado com excelência. O profissional demonstrou grande conhecimento e atenção aos detalhes, superando minhas expectativas.", "Anderson Marques", "Avaliação no Google · Vespasiano"),
        ],
        "faq": [
            ("Vocês atendem Vespasiano?", "Sim. Vespasiano faz parte da nossa área de atendimento. Mande seu bairro no WhatsApp e agendamos a visita."),
            ("Dá para automatizar apartamento alugado?", "Dá. Usamos dispositivos que saem com você na mudança, sem obra e sem marcas na parede."),
            ("Meu imóvel ainda está na planta. Vale falar agora?", "Vale muito. Com a obra ainda aberta, deixamos a infraestrutura pronta e a automação sai mais completa e mais barata."),
        ],
    },
    {
        "slug": "confins",
        "nome": "Confins",
        "titulo": "Automação Residencial em Confins | Home Automation Technology",
        "descricao": "Automação residencial em Confins/MG: acompanhe sua casa pelo celular quando viajar, com câmeras, portão, luzes que simulam presença e alertas. Instalação e suporte na região.",
        "selo": "Casa vigiada até quando você viaja",
        "h1": 'Automação residencial em <span class="grad">Confins</span>',
        "sub": "Para quem passa dias fora: veja, controle e receba alertas da sua casa pelo celular, de qualquer lugar.",
        "intro": [
            "Em Confins, perto do aeroporto, muita gente trabalha viajando ou passa temporadas fora. A automação resolve justamente isso: você acompanha a casa à distância e ela parece ocupada mesmo vazia.",
            "As luzes acendem e apagam em horários diferentes para simular presença. As câmeras avisam quando detectam movimento, o portão abre pelo celular para quem você autorizar e sensores avisam sobre vazamento ou queda de energia.",
        ],
        "destaques": [
            ("lightbulb", "Simulação de presença", "Luzes e persianas mudam sozinhas para a casa parecer ocupada."),
            ("bell", "Alertas no celular", "Movimento, porta aberta, vazamento ou falta de energia: você fica sabendo na hora."),
            ("phone", "Controle de longe", "Abra o portão para a diarista ou o jardineiro sem estar em casa."),
        ],
        "depoimento": ("Profissional super competente, honesto e com opções de produtos. Super indico.", "Flavio Rabelo", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("Vocês atendem Confins?", "Sim. Confins fica na nossa área de atendimento, ao lado de Lagoa Santa."),
            ("Consigo ver a casa quando estou viajando?", "Sim. Com internet em casa, você vê as câmeras, recebe alertas e controla luzes e portão de qualquer lugar do mundo."),
            ("E se a internet ou a energia cair enquanto eu estiver fora?", "Planejamos para isso: as automações locais continuam funcionando sem internet, e você recebe um aviso quando a casa volta a ficar online."),
        ],
    },
    {
        "slug": "sao-jose-da-lapa",
        "nome": "São José da Lapa",
        "titulo": "Automação Residencial em São José da Lapa | Home Automation Technology",
        "descricao": "Automação residencial em São José da Lapa/MG: portão, câmeras, iluminação interna e externa, clima e som no celular. Projeto, instalação e pós-venda de quem está na região.",
        "selo": "Atendimento na região",
        "h1": 'Automação residencial em <span class="grad">São José da Lapa</span>',
        "sub": "Do portão ao quintal: segurança, luz e conforto da sua casa em um aplicativo só, com suporte de quem está pertinho.",
        "intro": [
            "São José da Lapa fica entre Lagoa Santa e Vespasiano, onde já atendemos todos os dias. Por isso a visita técnica, a instalação e o suporte depois da obra são rápidos.",
            "Em casa com quintal e área externa, o que mais faz diferença é a segurança: câmeras que avisam no celular, portão que abre pelo app e luzes externas que acendem sozinhas ao anoitecer. Por dentro, o mesmo app cuida de luzes, ar-condicionado e som.",
        ],
        "destaques": [
            ("camera-video", "Câmeras com alerta", "Veja a casa e o quintal pelo celular e receba aviso de movimento."),
            ("door-open", "Portão no celular", "Abra para quem chegou sem sair do sofá, ou de longe."),
            ("lightbulb", "Luz externa automática", "Acende ao anoitecer e apaga sozinha, sem esquecer ligada."),
        ],
        "depoimento": ("Melhor serviço, qualidade, pontualidade, tudo de bom! Obrigada pelo ótimo serviço, Home Automation.", "Patrícia Pires", "Avaliação no Google · Pedro Leopoldo"),
        "faq": [
            ("Vocês atendem São José da Lapa?", "Sim. São José da Lapa faz parte da nossa área de atendimento, entre Lagoa Santa e Vespasiano. Mande seu bairro no WhatsApp e agendamos a visita."),
            ("Dá para automatizar sem quebrar parede?", "Na maioria das casas, sim. Os interruptores touch inteligentes entram no lugar dos atuais, e câmeras e sensores podem ser sem fio."),
            ("Funciona se a internet cair?", "As automações da casa continuam funcionando sem internet. Só o acesso de fora de casa espera a conexão voltar."),
        ],
    },
    {
        "slug": "sao-jose-de-almeida",
        "nome": "São José de Almeida",
        "titulo": "Automação Residencial em São José de Almeida | Home Automation Technology",
        "descricao": "Automação residencial em São José de Almeida (Jaboticatubas/MG) para casas, sítios e chácaras: câmeras, portão, luzes e alertas no celular, mesmo longe. Instalação e suporte na região.",
        "selo": "Casas, sítios e chácaras",
        "h1": 'Automação residencial em <span class="grad">São José de Almeida</span>',
        "sub": "Acompanhe sua casa, sítio ou chácara pelo celular, esteja você lá ou a quilômetros de distância.",
        "intro": [
            "São José de Almeida, distrito de Jaboticatubas a caminho da Serra do Cipó, tem muitas casas de fim de semana, sítios e chácaras. Quem não está lá todo dia precisa saber o que acontece na propriedade.",
            "Com câmeras que avisam no celular, portão liberado de longe para o caseiro ou um prestador, e luzes que simulam presença, a casa fica vigiada mesmo vazia. Sensores avisam sobre falta de energia ou vazamento antes de o problema crescer.",
        ],
        "destaques": [
            ("camera-video", "Câmeras com alerta", "Veja a propriedade de longe e receba aviso de movimento."),
            ("phone", "Portão de longe", "Libere a entrada do caseiro ou de um prestador pelo app."),
            ("bell", "Alertas da casa", "Falta de energia, porta aberta ou vazamento: você fica sabendo na hora."),
        ],
        "depoimentos": [
            ("Contratar a Home Automation Technology foi a melhor decisão para a nossa casa. O nível de conforto e praticidade que ganhamos no dia a dia é surreal. A equipe foi extremamente profissional e atenciosa, desde o planejamento até a instalação final. Recomendo de olhos fechados!", "Hélio Ferreira", "São José de Almeida"),
        ],
        "faq": [
            ("Vocês atendem São José de Almeida?", "Sim. São José de Almeida faz parte da nossa área de atendimento, perto de Lagoa Santa. Mande sua localização no WhatsApp e agendamos a visita."),
            ("E se a internet do sítio for fraca?", "Avaliamos o sinal na visita técnica. As automações locais funcionam sem internet, e indicamos a melhor forma de levar conexão às câmeras."),
            ("Consigo ver a casa quando não estou lá?", "Sim. Com internet no local, você vê as câmeras, recebe alertas e abre o portão de qualquer lugar."),
        ],
    },
    {
        "slug": "belo-horizonte",
        "nome": "Belo Horizonte",
        "titulo": "Automação Residencial em Belo Horizonte | Home Automation Technology",
        "descricao": "Automação residencial em Belo Horizonte/MG: iluminação, home cinema, som ambiente, câmeras, clima e cortinas em casas e apartamentos. Projeto, instalação e suporte.",
        "selo": "Também em BH",
        "h1": 'Automação residencial em <span class="grad">Belo Horizonte</span>',
        "sub": "Casas e apartamentos em BH com luz, som, cinema, clima e segurança em um único aplicativo, ou pela voz.",
        "intro": [
            "Além de Lagoa Santa e região, atendemos casas e apartamentos em Belo Horizonte. Mande seu bairro pelo WhatsApp e confirmamos o atendimento e a data da visita técnica.",
            "Em BH, o mais pedido é conforto: cenas de iluminação para cada momento, home cinema e som ambiente, ar-condicionado e cortinas no celular. E segurança integrada, com câmeras, fechadura digital e interfone no mesmo app.",
        ],
        "destaques": [
            ("film", "Home cinema e som", "Cinema em casa e música em cada ambiente, tudo com um toque."),
            ("sliders", "Cenas de iluminação", "\"Jantar\", \"Filme\", \"Boa noite\": a casa inteira muda com um comando."),
            ("snow", "Clima e cortinas", "Ar-condicionado e cortinas no app, em horários ou pela voz."),
        ],
        "depoimento": ("Empresa séria e eficiente, trabalho de qualidade e profissionais qualificados. Super indico.", "Freitas", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("Vocês atendem todos os bairros de BH?", "Atendemos Belo Horizonte mediante agendamento. Mande seu bairro no WhatsApp e confirmamos a data da visita técnica."),
            ("Dá para automatizar apartamento sem obra?", "Na maioria dos casos, sim. Os interruptores touch inteligentes entram no lugar dos atuais, o ar e a TV são controlados por infravermelho e as cortinas que já existem ganham motor."),
            ("Funciona com Alexa e Google?", "Sim. Integramos Alexa e Google Assistente para você controlar luzes, cenas, ar e cortinas pela voz."),
        ],
    },
]

# Páginas por serviço: /<slug>/ (2026-11-28). "card" = ícone, título e resumo do cartão
# que aparece nas outras páginas com o link "Saiba mais".
SERVICOS = [
    {
        "slug": "iluminacao-inteligente",
        "card": ("lightbulb", "Iluminação Inteligente", "Cenas, horários e controle por voz, sem trocar a instalação inteira."),
        "titulo": "Iluminação Inteligente em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Iluminação inteligente para casas e apartamentos em Lagoa Santa, Vespasiano, Pedro Leopoldo e região: cenas, dimerização, horários, sensores e controle por voz, sem quebrar parede.",
        "selo": "Iluminação",
        "h1": 'Iluminação <span class="grad">inteligente</span>',
        "sub": "A luz certa para cada momento, com um toque no celular, pela voz ou sozinha no horário certo.",
        "cta": "Quero iluminação inteligente",
        "h2": "Luz que se ajusta à sua rotina",
        "intro": [
            "Com a iluminação automatizada você cria cenas como \"Jantar\", \"Filme\" e \"Boa noite\": um comando e a casa inteira muda, com cada luz na intensidade certa.",
            "Na maioria das casas não precisa quebrar parede. Os interruptores comuns dão lugar a interruptores touch inteligentes, instalados nas mesmas caixinhas.",
        ],
        "destaques": [
            ("sliders", "Cenas e dimerização", "Intensidade e cor de cada luz ajustadas para o momento."),
            ("clock", "Horários e sensores", "Acende ao anoitecer, apaga quando o cômodo fica vazio."),
            ("mic", "Pela voz", "Alexa e Google Assistente controlam tudo."),
        ],
        "depoimento": ("Atendimento ao cliente excelente. Serviço impecável.", "Lourdes Barbosa", "Avaliação no Google · Pedro Leopoldo"),
        "faq": [
            ("Preciso trocar os interruptores?", "Sim. Trabalhamos com interruptores touch inteligentes, instalados nas mesmas caixinhas dos atuais, sem quebrar parede. Em alguns casos, colocamos um módulo atrás do interruptor touch."),
            ("Funciona se a internet cair?", "Sim. As cenas e os interruptores funcionam na rede da casa. Só o controle de fora de casa espera a internet voltar."),
            ("Dá para começar por um cômodo só?", "Dá. Muita gente começa pela sala ou pela área externa e expande depois, usando o mesmo aplicativo."),
        ],
    },
    {
        "slug": "seguranca-e-cameras",
        "card": ("shield-lock", "Segurança Integrada", "Câmeras, sensores e alertas no celular, de onde você estiver."),
        "titulo": "Câmeras e Segurança Residencial em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Instalação de câmeras de segurança, sensores e alarmes integrados em Lagoa Santa e região: veja sua casa no celular, receba alertas de movimento e grave na nuvem ou no local.",
        "selo": "Segurança",
        "h1": 'Câmeras e <span class="grad">segurança integrada</span>',
        "sub": "Veja sua casa pelo celular, receba alertas na hora e saiba o que aconteceu enquanto você estava fora.",
        "cta": "Quero mais segurança em casa",
        "h2": "Sua casa vigiada, de onde você estiver",
        "intro": [
            "Câmeras, sensores de porta e de movimento trabalham juntos. Se algo acontecer, você recebe o aviso no celular e já abre a imagem da câmera certa.",
            "A segurança conversa com o resto da casa: as luzes acendem quando detectam movimento à noite e, quando você viaja, a casa simula presença.",
        ],
        "destaques": [
            ("camera-video", "Câmeras no celular", "Imagem ao vivo e gravações de qualquer lugar."),
            ("bell", "Alertas na hora", "Movimento, porta aberta ou sensor disparado avisam no celular."),
            ("hdd", "Gravação local ou na nuvem", "Você escolhe onde ficam as imagens."),
        ],
        "depoimento": ("Parabéns, excelente profissional! Sério, responsável e inovador!", "Davidson Coelho", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("As câmeras gravam sem internet?", "Com gravação local, sim. A internet só é necessária para ver as imagens de fora de casa."),
            ("Consigo ver as câmeras de mais de um celular?", "Sim. Toda a família pode ter acesso, cada um com o próprio login."),
            ("Vocês aproveitam câmeras que eu já tenho?", "Avaliamos na visita técnica. Muitas câmeras atuais podem ser integradas ao sistema."),
        ],
    },
    {
        "slug": "portao-e-fechadura-digital",
        "card": ("door-open", "Portões e Acesso", "Portão e fechadura no celular, com acesso temporário para visitas."),
        "titulo": "Portão pelo Celular e Fechadura Digital em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Automação de portão pelo celular e instalação de fechadura digital em Lagoa Santa e região: abra de longe, libere visitas com acesso temporário e saiba quem entrou.",
        "selo": "Portões e acesso",
        "h1": 'Portão no celular e <span class="grad">fechadura digital</span>',
        "sub": "Abra o portão de longe, libere a entrada de quem você quiser e saiba quem entrou, sem chave e sem controle remoto.",
        "cta": "Quero abrir o portão pelo celular",
        "h2": "Sem chave, sem controle perdido",
        "intro": [
            "O portão passa a abrir pelo celular, pela voz ou por uma cena: chegou em casa à noite, o portão abre e as luzes da garagem acendem.",
            "Com a fechadura digital você entra com senha, digital ou celular. Para a diarista ou um prestador, crie um acesso que só vale no dia e no horário combinados.",
        ],
        "destaques": [
            ("phone", "Abra de qualquer lugar", "Libere a entrada mesmo sem estar em casa."),
            ("key", "Acesso temporário", "Senhas que valem só no horário que você definir."),
            ("journal-text", "Histórico", "Saiba quem entrou e quando."),
        ],
        "depoimento": ("Trabalho impecável, vale muito a pena contratar a Home Automation.", "Elisangela Barboza", "Avaliação no Google · Pedro Leopoldo"),
        "faq": [
            ("Funciona com o motor de portão que eu já tenho?", "Na maioria dos casos, sim. Instalamos um módulo no motor atual, sem trocar o portão."),
            ("E se acabar a bateria da fechadura digital?", "A fechadura avisa com antecedência quando a bateria está baixa e tem entrada de emergência para não deixar ninguém do lado de fora."),
            ("O controle remoto antigo continua funcionando?", "Sim. O celular vira mais uma forma de abrir, sem tirar as que você já usa."),
        ],
    },
    {
        "slug": "climatizacao-automatica",
        "card": ("thermometer-sun", "Climatização Automática", "Ar-condicionado no celular, com a casa na temperatura certa quando você chegar."),
        "titulo": "Climatização Automática e Ar-Condicionado no Celular | Home Automation Technology",
        "descricao": "Automação de ar-condicionado em Lagoa Santa e região: ligue pelo celular ou pela voz, programe horários por cômodo e economize energia.",
        "selo": "Climatização",
        "h1": 'Climatização <span class="grad">automática</span>',
        "sub": "Chegue em casa com o quarto já na temperatura certa e nunca mais deixe o ar ligado à toa.",
        "cta": "Quero automatizar meu ar-condicionado",
        "h2": "Conforto sem desperdício",
        "intro": [
            "O ar-condicionado passa a ser controlado pelo celular ou pela voz, em qualquer cômodo, mesmo os aparelhos que só têm controle remoto.",
            "Programe horários e regras: o quarto esfria meia hora antes de dormir, e o ar desliga sozinho se uma janela ficar aberta ou se ninguém estiver em casa.",
        ],
        "destaques": [
            ("phone", "No celular e pela voz", "Ligue, desligue e ajuste de qualquer lugar."),
            ("clock", "Horários por cômodo", "Cada ambiente na temperatura certa, na hora certa."),
            ("lightning-charge", "Economia de energia", "Desliga sozinho quando não tem ninguém."),
        ],
        "depoimento": ("Muito, muito bom o seu trabalho. Recomendo a todos.", "Elaine Gonçalves", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("Funciona com meu ar-condicionado atual?", "Na grande maioria, sim. Aparelhos com controle remoto infravermelho podem ser automatizados sem troca."),
            ("Preciso de um aparelho por cômodo?", "Um pequeno módulo em cada cômodo com ar-condicionado. Ele fica discreto, perto do aparelho."),
            ("Dá para economizar energia?", "Sim. Desligar automaticamente quando ninguém está no cômodo evita horas de ar ligado à toa."),
        ],
    },
    {
        "slug": "som-ambiente",
        "card": ("speaker", "Sonorização de Ambientes", "Música em cada cômodo, controlada pelo celular."),
        "titulo": "Som Ambiente e Sonorização Residencial em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Som ambiente para casas em Lagoa Santa e região: música em cada cômodo, área gourmet e piscina, controlada pelo celular ou pela voz, com caixas embutidas e discretas.",
        "selo": "Som ambiente",
        "h1": 'Som <span class="grad">ambiente</span> na casa toda',
        "sub": "A música certa em cada ambiente, do jantar tranquilo à festa na área gourmet, com um toque no celular.",
        "cta": "Quero som ambiente",
        "h2": "Música em cada canto da casa",
        "intro": [
            "Caixas embutidas no teto ou na parede levam o som para a sala, a cozinha, a varanda e a área da piscina, sem fios aparentes.",
            "Cada ambiente pode tocar uma música diferente, ou a casa inteira a mesma. Tudo pelo celular, com Spotify e outros aplicativos, ou pela voz.",
        ],
        "destaques": [
            ("music-note-beamed", "Um som por ambiente", "Cada cômodo com a sua música e o seu volume."),
            ("speaker", "Caixas discretas", "Embutidas no teto ou na parede, sem fios à mostra."),
            ("phone", "Pelo celular", "Spotify e outros apps, ou comandos de voz."),
        ],
        "depoimento": ("A melhor empresa de automação residencial 👏🏻👏🏻👏🏻 Recomendo de olhos fechados!", "Rute Ester", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("Precisa quebrar parede ou forro?", "Depende do imóvel. Em casas em obra deixamos tudo embutido; em casas prontas usamos o forro ou soluções sem quebra."),
            ("Funciona na área externa e na piscina?", "Sim. Usamos caixas próprias para áreas externas, resistentes a sol e chuva."),
            ("Posso usar o Spotify?", "Pode. O sistema toca Spotify e outros aplicativos de música direto do celular."),
        ],
    },
    {
        "slug": "cortinas-e-persianas-automatizadas",
        "card": ("window-sidebar", "Cortinas e Persianas", "Abrem com o sol, fecham à noite ou quando você mandar."),
        "titulo": "Cortinas e Persianas Automatizadas em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Automação de cortinas e persianas em Lagoa Santa e região: motores silenciosos, controle pelo celular ou pela voz e horários programados para abrir e fechar.",
        "selo": "Cortinas e persianas",
        "h1": 'Cortinas e persianas <span class="grad">automatizadas</span>',
        "sub": "Controle a luz natural com um toque: as cortinas abrem de manhã, fecham à noite e se ajustam ao sol.",
        "cta": "Quero cortinas automatizadas",
        "h2": "A luz natural do jeito que você quer",
        "intro": [
            "Motores silenciosos abrem e fecham cortinas e persianas pelo celular, pela voz ou em horários programados.",
            "Elas entram nas cenas da casa: no \"Filme\", a cortina fecha e a luz baixa; de manhã, abrem devagar para você acordar com luz natural.",
        ],
        "destaques": [
            ("volume-mute", "Motores silenciosos", "Movimento suave, sem barulho."),
            ("brightness-high", "Programadas pelo sol", "Abrem e fecham em horários ou conforme a luz."),
            ("mic", "Pela voz", "\"Alexa, fechar a cortina da sala.\""),
        ],
        "depoimento": ("Trabalho de qualidade e excelência.", "Rogerio Barbosa Ferreira", "Avaliação no Google · Pedro Leopoldo"),
        "faq": [
            ("Dá para automatizar a cortina que eu já tenho?", "Em muitos casos, sim. Avaliamos o trilho e o tecido na visita técnica."),
            ("E se faltar energia?", "A cortina pode ser aberta e fechada na mão, e volta a funcionar sozinha quando a energia volta."),
            ("Funciona em persiana externa e toldo?", "Sim. Persianas, rolôs, blackouts e toldos podem ser motorizados."),
        ],
    },
    {
        "slug": "home-cinema",
        "card": ("film", "Home Cinema", "Uma cena e a sala se prepara: luz baixa, cortina fechada, som e tela prontos."),
        "titulo": "Home Cinema e Home Theater em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Projeto e instalação de home cinema em Lagoa Santa e região: som envolvente, tela ou projetor e uma cena que prepara a sala inteira com um toque.",
        "selo": "Home cinema",
        "h1": 'Home <span class="grad">cinema</span> de verdade',
        "sub": "Sinta cada detalhe, ouça cada sussurro. Um toque e a sala inteira se prepara para o filme.",
        "cta": "Quero um home cinema",
        "h2": "Cinema em casa, com um toque",
        "intro": [
            "Projetamos o home cinema para a sua sala: posição das caixas, tela ou projetor e o som ajustado para o tamanho do ambiente.",
            "Com a automação, a cena \"Filme\" baixa as luzes, fecha a cortina, liga a TV e o som na entrada certa. Sem cinco controles remotos.",
        ],
        "destaques": [
            ("speaker", "Som envolvente", "Caixas posicionadas para o seu ambiente."),
            ("magic", "Cena \"Filme\"", "Luz, cortina, TV e som prontos com um toque."),
            ("controller", "Um controle só", "Tudo no celular ou em um único controle."),
        ],
        "depoimento": ("Empresa séria e eficiente, trabalho de qualidade e profissionais qualificados. Super indico.", "Freitas", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("Preciso de uma sala só para o cinema?", "Não. A maioria dos projetos é na própria sala de TV, com caixas discretas."),
            ("Vocês aproveitam a TV e o som que eu já tenho?", "Avaliamos na visita. Muitas vezes dá para integrar o que você já tem e completar o resto."),
            ("Dá para controlar tudo pela voz?", "Sim. \"Alexa, modo cinema\" e a sala inteira se prepara."),
        ],
    },
    {
        "slug": "controle-por-voz-alexa-google",
        "card": ("mic", "Controle por Voz", "Alexa e Google Assistente controlando a casa inteira."),
        "titulo": "Casa com Alexa e Google Assistente: Controle por Voz | Home Automation Technology",
        "descricao": "Integração da casa com Alexa e Google Assistente em Lagoa Santa e região: luzes, cortinas, ar-condicionado, portão e cenas controlados pela voz.",
        "selo": "Controle por voz",
        "h1": 'Sua casa obedecendo <span class="grad">à sua voz</span>',
        "sub": "Luzes, cortinas, ar, som e portão com comandos simples para a Alexa ou o Google Assistente.",
        "cta": "Quero controlar a casa pela voz",
        "h2": "Fale, e a casa responde",
        "intro": [
            "Integramos a casa inteira com a Alexa ou o Google Assistente: \"Alexa, boa noite\" apaga as luzes, fecha as cortinas e liga o ar do quarto.",
            "A voz é uma forma a mais de controlar. Os interruptores, o celular e as automações continuam funcionando.",
        ],
        "destaques": [
            ("chat-dots", "Comandos simples", "Fale do jeito que você já fala."),
            ("collection", "Cenas pela voz", "Um comando muda a casa inteira."),
            ("people", "Para toda a família", "Fácil até para quem não gosta de tecnologia."),
        ],
        "depoimento": ("Desde o primeiro contato, o atendimento foi impecável. A equipe entendeu exatamente o que eu queria e superou todas as minhas expectativas. O pós-venda também é excelente, sempre dispostos a ajudar. Serviço de primeira qualidade!", "Gilberto B.", "Pedro Leopoldo"),
        "faq": [
            ("Funciona com Alexa e com Google?", "Sim. Integramos com os dois. Você escolhe o que preferir, ou usa os dois."),
            ("Já tenho uma Echo Dot. Aproveita?", "Aproveita. Os dispositivos que você já tem entram no sistema."),
            ("E se a assistente não entender?", "O celular e os interruptores continuam funcionando. A voz é só mais uma opção."),
        ],
    },
    {
        "slug": "automacao-de-piscina",
        "card": ("water", "Automação de Piscina", "Cascata, iluminação e hidromassagem com um toque."),
        "titulo": "Automação de Piscina em Lagoa Santa e Região | Home Automation Technology",
        "descricao": "Automação de piscina em Lagoa Santa e região: cascata, iluminação, bomba, aquecimento e hidromassagem controlados pelo celular, com horários programados.",
        "selo": "Piscina",
        "h1": 'Automação de <span class="grad">piscina</span>',
        "sub": "Cascata, iluminação, filtragem e hidromassagem com um toque no celular, ou no horário programado.",
        "cta": "Quero automatizar minha piscina",
        "h2": "A piscina pronta quando você chega",
        "intro": [
            "Ligue a cascata, a iluminação e a hidromassagem pelo celular, sem ir até a casa de máquinas.",
            "A filtragem roda sozinha nos horários programados, e a área da piscina entra nas cenas: em \"Festa\", liga a luz da piscina, o som da área gourmet e a cascata.",
        ],
        "destaques": [
            ("droplet", "Cascata e hidro", "Liga e desliga pelo celular."),
            ("lightbulb", "Iluminação da piscina", "Cores e cenas para cada ocasião."),
            ("clock", "Filtragem programada", "A bomba roda sozinha no horário certo."),
        ],
        "depoimento": ("Profissional super competente, honesto e com opções de produtos. Super indico.", "Flavio Rabelo", "Avaliação no Google · Lagoa Santa"),
        "faq": [
            ("Funciona com a bomba e o quadro que eu já tenho?", "Na maioria dos casos, sim. Instalamos módulos no quadro da casa de máquinas."),
            ("Dá para programar a filtragem?", "Sim. A bomba liga e desliga sozinha nos horários que você definir."),
            ("Posso ligar o aquecimento antes de chegar?", "Se a piscina tiver aquecedor elétrico ou bomba de calor, dá para ligar pelo celular antes de chegar."),
        ],
    },
    {
        "slug": "portaria-inteligente-condominio",
        "card": ("buildings", "Portaria de Condomínio", "Sentinel: o morador abre o portão pelo celular, com histórico e controle de acesso."),
        "titulo": "Portaria Inteligente para Condomínios: Portão pelo Celular | Home Automation Technology",
        "descricao": "Sentinel, a portaria inteligente da HAT para condomínios em Lagoa Santa e região: o morador abre o portão pelo celular, com cadastro aprovado pela administração, histórico e relatórios.",
        "selo": "Para condomínios · Sentinel",
        "h1": 'Portaria inteligente para <span class="grad">condomínios</span>',
        "sub": "Com o Sentinel, cada morador autorizado abre o portão pelo celular, e a administração controla quem entra, quando e por onde.",
        "cta": "Quero o Sentinel no meu condomínio",
        "h2": "O celular vira a chave do condomínio",
        "intro": [
            "O Sentinel é o sistema da HAT para condomínios. O morador abre o portão de entrada ou de saída com um toque no celular e recebe a confirmação na hora.",
            "A administração aprova cada cadastro e pode pausar ou remover o acesso de um morador ou de uma casa inteira em segundos. Cada abertura fica registrada.",
        ],
        "destaques": [
            ("person-check", "Cadastro com aprovação", "Só entra quem a administração liberou."),
            ("journal-text", "Histórico e relatório", "Cada abertura registrada, com relatório em PDF."),
            ("hdd-network", "Na rede do condomínio", "Comando direto ao portão, com backup diário e aviso se algo sair do ar."),
        ],
        "depoimento": ("Contratar a Home Automation Technology foi a melhor decisão para a nossa casa. O nível de conforto e praticidade que ganhamos no dia a dia é surreal. A equipe foi extremamente profissional e atenciosa, desde o planejamento até a instalação final. Recomendo de olhos fechados!", "Hélio Ferreira", "Condomínio Estâncias da Serra, Lagoa Santa"),
        "faq": [
            ("Precisa trocar o portão ou o motor?", "Não. O Sentinel é ligado aos motores que o condomínio já tem."),
            ("E os moradores que não usam celular?", "Definimos isso com a administração na implantação. O celular pode ser mais uma forma de abrir, sem tirar os controles em uso."),
            ("A administração recebe comunicados e relatórios?", "Sim. Os relatórios saem em PDF, e os comunicados da administração chegam direto no celular dos moradores."),
        ],
    },
]

e = html.escape


def zap(texto):
    return f"https://wa.me/{ZAP}?text={quote(texto)}"


def url_servico(sv):
    return f"/{sv['slug']}/"


def cartoes(lista):
    return "\n".join(
        f'                    <div class="col-lg-4 col-md-6"><div class="servico-card"><i class="icon bi bi-{sv["card"][0]}"></i><h3>{sv["card"][1]}</h3><p>{sv["card"][2]}</p>'
        f'<a class="saiba-mais stretched-link" href="{url_servico(sv)}">Saiba mais <i class="bi bi-arrow-right"></i></a></div></div>' for sv in lista)


def pagina(c, tipo="cidade"):
    cidade = tipo == "cidade"
    nome = c["nome"] if cidade else c["card"][1]
    url = f"{SITE}/automacao-residencial-{c['slug']}/" if cidade else f"{SITE}{url_servico(c)}"
    msg = (f"Olá! Vi o site e quero um projeto de automação para minha casa em {nome}." if cidade
           else f"Olá! Vi o site e quero saber mais sobre {nome.lower()}.")
    x = c["slug"].replace("-", "_")
    ev, ev_fim, ev_flut = ((f"cidade_{x}", f"cidade_{x}_fim", f"flutuante_{x}") if cidade
                           else (f"servico_{x}", f"servico_{x}_fim", f"flutuante_servico_{x}"))
    trilha = f"Automação residencial em {nome}" if cidade else nome
    area = ({"@type": "City", "name": nome, "address": {"@type": "PostalAddress", "addressRegion": "MG", "addressCountry": "BR"}} if cidade
            else [{"@type": "City", "name": o["nome"]} for o in CIDADES])
    schema_negocio = {
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": "Automação residencial" if cidade else nome,
        "name": trilha,
        "url": url,
        "areaServed": area,
        "provider": {
            "@type": "LocalBusiness", "name": "Home Automation Technology", "url": f"{SITE}/",
            "telephone": "+5531995012927", "image": f"{SITE}/images/logo-original.jpeg",
            "address": {"@type": "PostalAddress", "addressLocality": "Lagoa Santa", "addressRegion": "MG", "addressCountry": "BR"},
        },
    }
    schema_faq = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in c["faq"]],
    }
    schema_trilha = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": trilha, "item": url},
        ],
    }
    j = lambda o: json.dumps(o, ensure_ascii=False, indent=1)

    intro = "\n".join(f"                        <p>{p}</p>" for p in c["intro"])
    destaques = "\n".join(
        f'                            <li><i class="bi bi-{i}"></i><div><b>{t}</b><span>{d}</span></div></li>' for i, t, d in c["destaques"])
    servicos = cartoes([sv for sv in SERVICOS if sv is not c and (not cidade or sv["slug"] != "portaria-inteligente-condominio")])
    deps = c.get("depoimentos") or [c["depoimento"]]   # uma cidade pode ter vários
    origem = lambda o: ('<i class="bi bi-google"></i> ' if o.startswith("Avaliação no Google") else "") + e(o)
    depoimentos = "\n".join(
        f'''                    <div class="testimonial-card"><span class="aspas">“</span><span class="estrelas" aria-label="5 estrelas">★★★★★</span><p>{e(dt)}</p><span class="author">{e(dn)}</span><span class="origem">{origem(do)}</span></div>'''
        for dt, dn, do in deps)
    deps_cls = " varios" if len(deps) > 1 else ""
    faq = "\n".join(
        f'''                    <div class="accordion-item">
                        <h3 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#cf{n}" aria-expanded="false" aria-controls="cf{n}">{e(q)}</button></h3>
                        <div id="cf{n}" class="accordion-collapse collapse" data-bs-parent="#faqCidade"><div class="accordion-body">{e(r)}</div></div>
                    </div>''' for n, (q, r) in enumerate(c["faq"], 1))
    atual = ' aria-current="page"'
    outras = "".join(
        f'<a href="/automacao-residencial-{o["slug"]}/"{atual if o is c else ""}>{o["nome"]}</a>' for o in CIDADES)
    rod_cidades = "".join(f'<a href="/automacao-residencial-{o["slug"]}/">{o["nome"]}</a>' for o in CIDADES)
    rod_servicos = "".join(f'<a href="{url_servico(sv)}">{sv["card"][1]}</a>' for sv in SERVICOS)
    cta = f"Quero um projeto em {nome}" if cidade else c["cta"]
    sobre, h2 = ((f"{nome} e região", f"Automação pensada para as casas de {nome}") if cidade else ("Como funciona", c["h2"]))
    sol_sobre, sol_h2, sol_p = (("Soluções", "O que dá para automatizar na sua casa", "Tudo em um só aplicativo, com Alexa e Google, e funcionando mesmo se a internet cair.") if cidade
                                else ("Outras soluções", "Combine com o resto da casa", "Cada solução funciona sozinha e fica ainda melhor integrada, tudo em um só aplicativo."))
    faq_h2 = f"Perguntas de quem mora em {nome}" if cidade else f"Perguntas sobre {nome.lower()}"
    fim_h2 = f"Vamos projetar a sua casa em {nome}?" if cidade else "Vamos conversar sobre o seu projeto?"
    lista_txt = "Também atendemos:" if cidade else "Atendemos em:"

    return f'''<!DOCTYPE html>
<!-- Gerado por _ferramentas/gerar_cidades.py. Não edite à mão: edite o script e rode de novo. -->
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(c["titulo"])}</title>
    <meta name="description" content="{e(c["descricao"])}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{url}">

    <link rel="icon" type="image/png" sizes="32x32" href="/images/favicon.png">
    <link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
    <link rel="manifest" href="/site.webmanifest">

    <meta property="og:type" content="website">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:site_name" content="Home Automation Technology">
    <meta property="og:title" content="{e(c["titulo"])}">
    <meta property="og:description" content="{e(c["descricao"])}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/images/og-lagoa-santa-regiao.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="theme-color" content="#05080f">

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&family=Poppins:wght@600;700&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-T3c6CoIi6uLrA9TneNEoa7RxnatzjcDSCmG1MXxSR1GAsXEV/Dwwykc2MPK8M2HN" crossorigin="anonymous">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.5/font/bootstrap-icons.css">
    <link rel="stylesheet" href="/style.css">

    <script type="application/ld+json">
{j(schema_negocio)}
    </script>
    <script type="application/ld+json">
{j(schema_faq)}
    </script>
    <script type="application/ld+json">
{j(schema_trilha)}
    </script>
    <script src="/medicao.js" defer></script>
</head>
<body>
    <header class="header fixed-top" id="topo">
        <nav class="navbar navbar-expand-lg navbar-dark">
            <div class="container">
                <a class="navbar-brand" href="/"><img src="/images/logo-nav.webp" alt="Home Automation Technology" class="logo-img" width="1022" height="398"></a>
                <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Abrir menu">
                    <span class="navbar-toggler-icon"></span>
                </button>
                <div class="collapse navbar-collapse" id="navbarNav">
                    <ul class="navbar-nav ms-auto align-items-lg-center">
                        <li class="nav-item"><a class="nav-link" href="#solucoes">Soluções</a></li>
                        <li class="nav-item"><a class="nav-link" href="/#portfolio">Projetos</a></li>
                        <li class="nav-item"><a class="nav-link" href="#duvidas">Dúvidas</a></li>
                        <li class="nav-item"><a class="nav-link" href="/">Página inicial</a></li>
                        <li class="nav-item ms-lg-2"><a class="btn btn-neon btn-sm" href="/#simulador">Pedir orçamento</a></li>
                    </ul>
                </div>
            </div>
        </nav>
    </header>

    <main>
        <section class="hero hero-cidade">
            <div class="container">
                <nav class="trilha" aria-label="Você está em"><a href="/">Início</a> › {trilha}</nav>
                <div class="row">
                    <div class="col-lg-9 hero-texto">
                        <span class="selo"><span class="led"></span> {e(c["selo"])}</span>
                        <h1>{c["h1"]}</h1>
                        <p class="hero-sub">{e(c["sub"])}</p>
                        <div class="hero-ctas">
                            <a href="{zap(msg)}" target="_blank" rel="noopener noreferrer" class="btn btn-whats btn-lg" data-evento="whatsapp_{ev}"><i class="bi bi-whatsapp"></i> {e(cta)}</a>
                            <a href="/#simulador" class="btn btn-contorno btn-lg"><i class="bi bi-calculator"></i> Montar meu projeto</a>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section>
            <div class="container">
                <div class="row gy-5 align-items-center">
                    <div class="col-lg-6 cidade-texto revela">
                        <span class="sobretitulo">{e(sobre)}</span>
                        <h2 class="mt-2 mb-4">{e(h2)}</h2>
{intro}
                    </div>
                    <div class="col-lg-6 revela" style="--atraso:.1s">
                        <ul class="cidade-destaques">
{destaques}
                        </ul>
                    </div>
                </div>
            </div>
        </section>

        <section id="solucoes">
            <div class="container">
                <div class="titulo-secao revela">
                    <span class="sobretitulo">{sol_sobre}</span>
                    <h2>{sol_h2}</h2>
                    <p>{sol_p}</p>
                </div>
                <div class="row g-4 revela">
{servicos}
                </div>
            </div>
        </section>

        <section>
            <div class="container">
                <div class="titulo-secao revela">
                    <span class="sobretitulo">Clientes</span>
                    <h2>Quem automatizou, recomenda</h2>
                    <p><span class="nota-google">★ 5,0</span> no Google, com todas as avaliações em 5 estrelas.</p>
                </div>
                <div class="cidade-depoimento{deps_cls} revela">
{depoimentos}
                </div>
                <div class="text-center mt-4 revela">
                    <a href="/#depoimentos" class="btn btn-contorno"><i class="bi bi-chat-quote"></i> Ver todas as avaliações</a>
                </div>
            </div>
        </section>

        <section id="duvidas">
            <div class="container">
                <div class="titulo-secao revela">
                    <span class="sobretitulo">Dúvidas</span>
                    <h2>{e(faq_h2)}</h2>
                </div>
                <div class="accordion faq-lista revela" id="faqCidade">
{faq}
                </div>
            </div>
        </section>

        <section>
            <div class="container text-center">
                <div class="titulo-secao revela">
                    <h2>{e(fim_h2)}</h2>
                    <p>Conte o que você imagina. A gente responde com ideias e um orçamento sob medida.</p>
                </div>
                <a href="{zap(msg)}" target="_blank" rel="noopener noreferrer" class="btn btn-whats btn-lg revela" data-evento="whatsapp_{ev_fim}"><i class="bi bi-whatsapp"></i> Chamar no WhatsApp</a>
                <p class="mt-5 mb-3 text-white-50">{lista_txt}</p>
                <nav class="cidades-links" aria-label="Cidades atendidas">{outras}</nav>
            </div>
        </section>
    </main>

    <a href="{zap(msg)}" target="_blank" rel="noopener noreferrer" class="whatsapp-float" aria-label="Fale conosco pelo WhatsApp" data-evento="whatsapp_{ev_flut}">
        <i class="bi bi-whatsapp"></i>
    </a>

    <footer class="footer">
        <div class="container">
            <div class="row gy-4 align-items-center">
                <div class="col-lg-4 text-center text-lg-start">
                    <img src="/images/logo-nav.webp" alt="Home Automation Technology" class="footer-logo" width="1022" height="398" loading="lazy">
                    <p class="mt-3 mb-0">Automação residencial em Lagoa Santa e região. Sua casa inteligente, do jeito que você imagina.</p>
                </div>
                <div class="col-lg-4 text-center">
                    <nav class="footer-links">
                        <a href="/#servicos">Soluções</a><a href="/#como-funciona">Como funciona</a><a href="/#portfolio">Projetos</a><a href="/#faq">Dúvidas</a><a href="/#contato">Contato</a>
                    </nav>
                </div>
                <div class="col-lg-4 text-center text-lg-end">
                    <a href="https://www.instagram.com/homeautomationtechnology_" target="_blank" rel="noopener noreferrer" class="footer-social" aria-label="Instagram"><i class="bi bi-instagram"></i></a>
                    <a href="https://wa.me/{ZAP}" target="_blank" rel="noopener noreferrer" class="footer-social" aria-label="WhatsApp"><i class="bi bi-whatsapp"></i></a>
                    <a href="mailto:1.home.automation.technology@gmail.com" class="footer-social" aria-label="E-mail"><i class="bi bi-envelope"></i></a>
                </div>
            </div>
            <nav class="footer-cidades" aria-label="Serviços">Serviços: {rod_servicos}</nav>
            <nav class="footer-cidades" aria-label="Cidades atendidas">Automação residencial em: {rod_cidades}</nav>
            <div class="footer-base">
                <span>© <span id="ano">{date.today().year}</span> Home Automation Technology. Todos os direitos reservados.</span>
                <span><a href="/privacidade.html">Política de Privacidade</a> · <button type="button" class="link-cookies" data-cookies>Preferências de cookies</button></span>
            </div>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js" integrity="sha384-C6RzsynM9kWDrMNeT87bh95OGNyZPhcTNXj1NW7RuBCsyN/o0jlpcV8Qyq46cDfL" crossorigin="anonymous"></script>
    <script src="/site.js"></script>
</body>
</html>
'''


def sitemap():
    hoje = date.today().isoformat()
    urls = [(f"{SITE}/", "monthly", "1.0")] + [
        (f"{SITE}/automacao-residencial-{c['slug']}/", "monthly", "0.8") for c in CIDADES] + [
        (f"{SITE}{url_servico(sv)}", "monthly", "0.8") for sv in SERVICOS]
    corpo = "\n".join(
        f"    <url>\n        <loc>{u}</loc>\n        <lastmod>{hoje}</lastmod>\n        <changefreq>{f}</changefreq>\n        <priority>{p}</priority>\n    </url>"
        for u, f, p in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{corpo}\n</urlset>\n'


if __name__ == "__main__":
    for c in CIDADES:
        pasta = os.path.join(RAIZ, f"automacao-residencial-{c['slug']}")
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(pasta, "index.html"), "w", encoding="utf-8") as f:
            f.write(pagina(c))
        print("ok", pasta)
    for sv in SERVICOS:
        pasta = os.path.join(RAIZ, sv["slug"])
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(pasta, "index.html"), "w", encoding="utf-8") as f:
            f.write(pagina(sv, "servico"))
        print("ok", pasta)
    with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap())
    print("ok sitemap.xml")
