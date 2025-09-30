import streamlit as st

generos = {
    'Sertanejo' : {
    'Marilia Mendonça' : 'https://www.youtube.com/watch?v=eCyMh-mZ1B0&list=RDeCyMh-mZ1B0&start_radio=1',
    'Simone e Simaria' : 'https://www.youtube.com/watch?v=f7JH1tXHq1M&list=RDf7JH1tXHq1M&start_radio=1',
    'Maiara e Maraisa' : 'https://www.youtube.com/watch?v=2tHUqEdQTqA&list=RD2tHUqEdQTqA&start_radio=1',
    'jorge e mateus' :  'https://www.youtube.com/watch?v=pQGss755yxI&list=RDpQGss755yxI&start_radio=1',
    },

    'Funk' : {
    "Anitta" : 'https://www.youtube.com/watch?v=2IsE4U636yQ&list=RD2IsE4U636yQ&start_radio=1',
    "mc Livinho" : 'https://www.youtube.com/watch?v=EIRt_EbFYWY&list=RDEIRt_EbFYWY&start_radio=1',
    "mc Pedrinho" : 'https://www.youtube.com/watch?v=-66gfh99HWQ&list=RD-66gfh99HWQ&start_radio=1',
    "mc Mirella" : 'https://www.youtube.com/watch?v=3IA2DWwCZoI&list=RD3IA2DWwCZoI&start_radio=1'

    },

      "trap" : {
          "Duquesa" : 'https://www.youtube.com/watch?v=bxaUiRqFFhg&list=RDbxaUiRqFFhg&start_radio=1',
          "veigh" : 'https://www.youtube.com/watch?v=AtolYzaMoXc&list=RDAtolYzaMoXc&start_radio=1',
          "orochi" : 'https://www.youtube.com/watch?v=2DXQqIat098&list=RD2DXQqIat098&start_radio=1',
          "cabelinho" : 'https://www.youtube.com/watch?v=BGl9t82kCt0&list=RDBGl9t82kCt0&start_radio=1',
      },


         "Forró" : {
             'Iguinho e Lulinha' : "https://www.youtube.com/watch?v=H-Zggz8dKWA&list=RDH-Zggz8dKWA&start_radio=1",
             'Natanzinho' : "https://www.youtube.com/watch?v=iFVEuiIX_WY&list=RDiFVEuiIX_WY&start_radio=1",
             'Xand Avião' : 'https://www.youtube.com/watch?v=5EuvLJPOuKo&list=RD5EuvLJPOuKo&start_radio=1',
             "Tarcisio do Arcodeon" : 'https://www.youtube.com/watch?v=mv7IFnlRldQ&list=RDmv7IFnlRldQ&start_radio=1',

         }
}
#------------------------------------------------- Sidebar

st.sidebar.title('angel harmony playlist')
st.sidebar.image('angel.png')

genero = st.sidebar.selectbox('Escolha um genero musical',generos.keys())

artista = st.sidebar.selectbox('Escolha um artista', generos[genero])


# ----------------------------------------------------------- Body
st.title(artista)
st.markdown('---')
video, sobre = st.tabs(['Vídeo', 'Sobre o artista'])

with video:
    st.video(generos[genero][artista])

with sobre:
    if artista == 'Marilia Mendonça':
        st.markdown("""
            Marília Dias Mendonça OMC[1] (Cristianópolis, 22 de julho de 1995 – Piedade de Caratinga, 5 de novembro de 2021) foi uma cantora, compositora e instrumentista brasileira. Reconhecida como
                     líder do subgênero musical feminejo — sertanejo por mulheres —,
                     sua contribuição para o empoderamento feminino revolucionou o universo da música sertaneja entre as décadas de 2010 e 2020.[2][3]

Em 2015, lançou seu EP de estreia homônimo, porém Mendonça só ganhou destaque após lançar seu primeiro DVD homônimo em 2016,
                     que lhe concedeu certificado de tripla platina pelas 240 mil cópias vendidas.
                     A canção "Infiel", incluída no álbum, tornou-se uma das músicas mais tocadas no Brasil e recebeu certificado de disco de diamante triplo,
                     fazendo Marília ganhar visibilidade nacional.[4]

Seu segundo álbum Realidade foi lançado em 2017 e recebeu uma indicação ao Grammy Latino na categoria Melhor Álbum de Música Sertaneja.[5] Em 2019, lançou Todos os Cantos, 
                    um projeto roteirizado com shows gravados pela cantora em todas as capitais do país.[6]
                     O álbum recebeu uma certificação de tripla platina pelas 240 mil cópias vendidas e rendeu à intérprete seu primeiro prêmio Grammy Latino,
                     vencido na categoria Melhor Álbum de Música Sertaneja.[7]

O single "Leão" do álbum póstumo Decretos Reais, recebeu certificado de disco de diamante sêxtuplo, equivalente a 360 milhões de streamings.[8] Mendonça morreu em 5 de novembro de 2021,
                     vítima de um acidente aéreo fatal em Piedade de Caratinga, Minas Gerais, cidade vizinha de Caratinga, onde realizaria um concerto.[9]




       """ )



    elif artista == 'Simone e Simaria':
        st.markdown("""
           Simone Mendes Rocha Diniz é uma cantora brasileira, conhecida por integrar a dupla Simone & Simaria entre 2012 e 2022.
                     A artista nasceu em 24 de maio de 1984, no município de Ubaú, na Bahia. A cantora faz dupla com a irmã, Simaria. Elas começaram a cantar ainda na infância.

O fim da dupla ocorreu após uma série de desavenças entre as irmãs provocadas por atrasos e falas polêmicas de Simaria. O desgaste teve início em junho de 2022 quando Simaria
                     não se apresentou no São João de Caruaru, Pernambuco.


     """)
 
    elif artista == "Maiara e Maraisa": 
        st.markdown("""
             Maiara & Maraisa é uma dupla sertaneja de cantoras, compositoras, multi-instrumentistas e empresárias brasileiras, formada pelas irmãs gêmeas Maiara Carla Henrique Pereira e Carla Maraisa Henrique Pereira. Consideradas a maior dupla sertaneja feminina da história[1][2], se tornaram conhecidas nacionalmente por hits como "10%",
                     "Medo Bobo", "Sorte que Cê Beija Bem", "A Culpa é Nossa", entre outros sucessos.       

""")
        
    elif artista == "Jorge e Mateus":
        (""" Jorge & Mateus é uma dupla brasileira de música sertaneja, formada em Itumbiara em 2005 pelos cantores Jorge Barcelos (vocal) e Mateus Liduário (vocal e guitarra).[1]

Precursores do sertanejo universitário, Jorge & Mateus lançaram seu álbum de estreia em 2007, Ao Vivo em Goiânia, produzido por Pinocchio,
 que alcançou popularidade no país através das canções "Pode Chorar", "De Tanto Te Querer" e "Tem Nada a Ver", o que fez a dupla investir em outros trabalhos ao vivo,
   que fortaleceram sua notoriedade. Em 2010, foi lançado Aí já Era, primeiro álbum de estúdio da dupla, que marcou o início da parceria com o produtor Dudu Borges, 
   que durou até Os Anjos Cantam em 2015.[2] O som da dupla, durante este período, ganhou influências de gêneros como o pop e folk rock, e os músicos chegaram a gravar um álbum em Londres.
     Ao longo da segunda metade da década de 2010, foi lançado Como. Sempre Feito. Nunca (2016) e Terra Sem CEP (2018) e, entre eles, um álbum comemorativo de 10 anos que reuniu mais de
       80 mil pessoas em Brasília em 2016. Nos últimos anos, a banda produziu Tudo em Paz (2021),
 É Simples Assim (2022) e Check-In (2024) e anunciou uma pausa de suas atividades.
            
        
    """)
        
    elif artista == "Anitta":
            st.markdown("""
               Larissa de Macedo Machado, mais conhecida como Anitta (Rio de Janeiro, 30 de março de 1993),[3] é uma cantora, compositora,
                         atriz e empresária brasileira.[4] Uma das artistas mais proeminentes do Brasil, tornou-se conhecida por seu estilo versátil e por misturar gêneros como pop, 
                        funk brasileiro, reggaeton e música eletrônica. Já recebeu ao longo da carreira oito MTV Europe Music Awards, quatro Latin American Music Awards,
                         três MTV Video Music Award de Melhor Artista Latino do Ano e um Prêmio da Música Brasileira, e duas indicações ao Grammy Awards e dez ao Grammy Latino,[5][6][7]
                         além de ser a artista feminina brasileira com mais entradas na Billboard Hot 100. 
                        É comumente conhecida como a "Rainha do pop brasileiro".[8]

""")
    elif artista == "mc livinho":
            st.markdown("""
                Oliver Decesary Santos[3] (São Paulo, 11 de novembro de 1994),[4] mais conhecido como MC Livinho ou simplesmente Livinho, é um cantor,
                         compositor e ex-futebolista brasileiro que atuava como atacante.
                         Seu último clube foi o Audax.

Livinho iniciou sua carreira na música em 2008, com o lançamento da canção "Origem", mas alcançou o primeiro reconhecimento apenas aos dezoito anos, em 2012, 
                        com a música "Mulher Kama Sutra". Tornou-se reconhecido pela mídia como um dos principais expoentes do estilo musical conhecido como funk ousadia
                        , o qual se destaca pelo erotismo lírico e conotação sexual das canções.

""")
    elif artista == "mc Pedrinho":
            st.markdown("""
               Pedro Maia Tempester, mais conhecido como MC Pedrinho (Cabreúva, 3 de maio de 2002), é um cantor brasileiro de funk ousadia, conhecido nacionalmente pelo hit "Dom Dom Dom",
                         o qual acumula mais de vinte milhões de visualizações em seu clipe oficial.[1] Pedrinho é conhecido nacionalmente por cantar músicas com líricos sexuais, 
                        considerados inadequados para a sua idade.[2] Suas músicas sofreram uma tentativa de proibição pelo Ministério Público dentro do território nacional.[3]

""")
    elif artista == "mc Mirella":
            st.markdown("""
               Mirella Sierra Fernandez, mais conhecida como MC Mirella ou Mirella (São Caetano do Sul, 8 de junho de 1998), é uma cantora,
                         compositora e dançarina de funk brasileira.[1]
Sua carreira no funk se iniciou em 2016 com a produtora musical RW, cantando canções de funk ousadia que em pouco tempo alcançaram milhares de visualizações no YouTube.
                         [2] Em julho de 2017, assinou contrato com a gravadora Warner Music Brasil e se tornou um dos principais nomes do gênero no país.[3]

""")
    elif artista == "Duquesa":
          st.markdown("""
             Jeysa Ribeiro (Feira de Santana, 1 de maio de 2000), mais conhecida pelo nome artístico de Duquesa, é uma cantora, rapper e compositora brasileira. 
                      Nascida e criada na cidade de Feira de Santana, no interior do estado da Bahia,
             ] Duquesa iniciou sua carreia aos 15 anos, em 2015, quando colaborou na música "Só guardei pra mim", do grupo também feirense Sincronia Primordial.
                       A rapper passou a viver da música quando assinou um contrato com a produtora musical brasileira Boogie Naipe, sob a qual lançou discos de sucesso, 
                      como seus mais recentes álbuns "Taurus" e "Taurus Vol.2".

Com produções que transitam do R&B ao trap,[1] Duquesa lançou em 2019 alguns trabalhos como o single "Diz"[2][3] e, participações nos discos da cantora Ju Moraes "Eu Quero Você" 
                      (2019)[4] e do rapper Rincon Sapiência "Amor e Calor" (2019).[5] Depois de fazer apresentações nos circuitos alternativos do Carnaval de Salvador em 2020,
                       a cantora prepara novos lançamentos pela Produtora Boogie Naipe ao longo deste ano ainda.[6][7]

""") 
          
    elif artista == "veigh": 
          st.markdown("""
             Thiago Veigh da Silva (Itapevi, 12 de setembro de 2001), conhecido mononimamente como Veigh,[1][2] é um rapper, cantor e compositor brasileiro. 
                      Em 2023 lançou seu álbum[3] "Dos Prédios Deluxe" alcançou recorde na estreia ficando em top global de streamings.[4][5]

Biografia
Criado na cidade de Itapevi, na Zona Oeste de São Paulo, Veigh sempre teve um interesse variado em atividades criativas e esportivas, 
                      antes de sua incursão no mundo da música, ele era um skatista e até participou de alguns campeonatos, além disso, trabalhou em um telemarketing[6][7] em Alphaville,
                       bairro nobre da grande São Paulo. Nessa época, após o expediente, gravava raps em estúdios do centro da capital paulistana. A dupla jornada desgastante,
                       o fez optar pela música, ao lado do produtor Nagalli, fundou a gravadora Supernova.[8]
        
""")
    elif artista == "orochi":
          st.markdown("""
            Flávio Cesar Costa de Castro[1] (São Gonçalo, 24 de março de 1999), mais conhecido como Orochi, é um rapper, cantor, compositor e empresário brasileiro.

Biografia e carreira
Orochi começou a fazer rap profissionalmente em 2013 aos 14 anos. Sua primeira batalha no campo profissional foi no bairro,
                       um campo de batalha em São Gonçalo, no Rio de Janeiro.[2] Sua primeira batalha foi na edição 91 da Batalha do Tanque,
                       onde venceu Malu na final.[3] Continuou nas batalhas, vencendo várias edições do Tanque, até meados de 2016, quando decidiu se afastar das batalhas após uma luta contra
                       Jhony MC, onde Jhony disse que Orochi só vencia batalhas por “panelinha”, o que deixou o MC chateado e acabou 
                      decidindo que seria melhor abandonar as batalhas por um tempo.[2] Ele ficou conhecido por seu trabalho com o grupo de hip hop Modestiaparte.
                       Ele é especialista no estilo trap-funk, conhecido pelos singles de sucesso "Poetas no Topo 2" e "Mainstreet".[4][2] Seu nome artístico foi baseado no personagem Orochi
                       de The King of Fighters que, quando incorporado, é o personagem mais forte do jogo.[2]

""")
    elif artista == "mc Cabelinho":
          st.markdown("""
             Victor Hugo Oliveira do Nascimento (Rio de Janeiro, 28 de janeiro de 1996), mais conhecido como MC Cabelinho, é um cantor,
                       compositor e ator brasileiro. Em 2019, estreou na atuação interpretando Farula, na telenovela Amor de Mãe.[2]

Cabelinho é um dos representantes do rap e do funk carioca.[3] Fez parte do projeto “Poesia Acústica”,
                       estando presente em 4 das 16 faixas. Possui diversos feats com grandes nomes da música
                      brasileira como Ludmilla, Gloria Groove, Belo, Xamã, Djonga e Anitta.[4]

""")
    elif artista == "Iguinho e Lulinha":
          st.markdown("""
              Iguinho & Lulinha é uma dupla de forró e piseiro brasileira formada pelos irmãos Wingles Belem Marques (Iguinho) (Canindé de São Francisco, 11 de dezembro de 2000)
                       e Willas Belem Marques (Lulinha) (Canindé de São Francisco, 24 de janeiro de 1999). Ficaram conhecidos nacionalmente pelo hit "Coração Acelera", uma versão de "Hear Me Now",
                       hit eletrônico em inglês, de 2016, dos brasileiros Alok, Bruno Martini e Zeeba.
                       Com a nova letra em português e o arranjo de vaquejada, a faixa disparou nas paradas de forró.[1]

Biografia
Filhos de Seu Isaque, um cantor de toadas, e Dona Cristina, Wingles e Willas nasceram e foram criados no pequeno povoado de Curituba,
                       em Canindé de São Francisco, no estado de Sergipe. Cantam juntos desde que Iguinho tinha 5 anos e o irmão, 7, 
                      sempre foram incentivados pela família, conhecida regionalmente pelas toadas, a cantar. O título da dupla é uma adaptação abrasileirada dos próprios nomes de batismo. 
                      Lulinha (apelido de infância de Willas) e Iguinho (Wingles) são filhos e netos de cantores de toadas da região, e bisnetos de Zé Leobino, um vaqueiro lendário do Sergipe.
                      [2]

""")
          
    elif artista == "":
          st.markdown("""
              Natanzinho Lima, nome artístico de Natã Lima Nascimento, começa em Itabaiana, no interior de Sergipe, onde o cantor nasceu. Desde cedo,
                       Natanzinho foi influenciado pela música nordestina, principalmente pelos ritmos de forró e piseiro, que marcaram sua infância e adolescência.

Crescendo em uma família humilde, o jovem sempre teve um forte apoio de seu pai, Fiote, que foi fundamental em sua educação e desenvolvimento como artista. 

Ainda criança, o artista passou a aprender a tocar violão de forma autodidata. Sua educação musical foi fortemente influenciada pela cultura local e pelos ritmos que marcaram a região nordestina. 

""")
          
    elif artista == "":
          st.markdown("""
              Xand Avião nasceu no ano de 1982 em Itaú, no Rio Grande do Norte. Depois, se mudou para Apodi, também no Rio Grande do Norte e, posteriormente,
                       para Exu, em Pernambuco. Começou sua carreira como vocalista na banda Estilo Musical. Em 2002, mudou-se para Fortaleza, onde recebeu o convite do empresário Zeca Aristides,
                       para integrar a banda Caviar com Rapadura. Também em 2002, recebeu o convite para compor a frente do novo projeto de Zequinha, Isaías Duarte, Carlos Aristides e Cláudio Mello:
                       o Aviões do Forró.

Xand é casado com Isabele Temóteo. Dessa união nasceram os filhos: José Enzo e Maria Isabella. Além deles, 
                      Xand tem outros dois filhos: Adryan Alexandre e Aguida Hadassa. Atualmente reside em Fortaleza.

""")
    elif artista == "":
          st.markdown("""
              Tarcísio nasceu em Campos Sales, no Ceará. Ficou conhecido através das redes sociais, tornando-se um dos nomes principais no mercado musical brasileiro em 2020.
                      Quando ainda era garoto, Tarcísio aprendeu a tocar violão, o seu primeiro instrumento. Em seguida, aprendeu a tocar sanfona. Aos 12 anos, subiu num palco para cantar, 
                      sendo a sua primeira apresentação em uma banda de forró da sua cidade natal. Quando completou 14 anos, começou a compor as sua primeiras músicas de sua autoria.[1]

Antes de se tornar conhecido, vendeu verduras na feira juntamente com o seu pai e também participou de algumas bandas de forró no Nordeste.[2] Logo depois, decidiu seguir carreira solo
                       usando o seu nome artístico "Tarcísio do Acordeon".[3][4]

Em 2020, lançou o álbum Diferente dos Iguais, o qual obteve o sétimo lugar entre as melhores estreias a nível mundial.[5]

""")
          

    