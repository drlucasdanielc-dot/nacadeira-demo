"""Correções da seção 8 (rascunho sujeito a revisão de especialista).
Uso: python patch-secao8.py <arquivo>  (ex.: src/data/clinicalSheets.ts)
Aplica cada troca somente se o texto antigo aparecer exatamente 1 vez."""
import sys, io
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
falhas = 0
ok = 0
R = [
# 1. Cirurgia: erro de texto
("com cureta de Lucas para", "com cureta para"),
# 2. Farmaco: afirmação ADA
("As diretrizes recentes da American Dental Association (ADA) reposicionaram a Azitromicina à frente da Clindamicina em infecções odontogênicas ambulatoriais de pacientes alérgicos à penicilina devido ao risco elevado de colite pseudomembranosa grave associada à Clindamicina.",
 "A diretriz da American Dental Association (ADA, 2019) reserva o antibiótico para casos com envolvimento sistêmico (febre, mal-estar) ou risco alto de progressão e prioriza o tratamento local. Em alergia à penicilina com histórico de anafilaxia, angioedema ou urticária, lista Azitromicina OU Clindamicina como opções, sem hierarquia entre elas: a Clindamicina traz alerta de C. difficile (inclusive após dose única) e a Azitromicina, de resistência bacteriana mais alta. Sem esse histórico, a ADA indica Cefalexina."),
("Azitromicina 500 mg (1ª opção) ou Clindamicina", "Azitromicina ou Clindamicina (ADA 2019)"),
("Azitromicina 500 mg (24/24h, 3-5 dias) ou Clindamicina 300-600 mg (6/6h ou 8/8h, 5-7 dias, com alerta de diarreia).",
 "Azitromicina (500 mg no 1º dia + 250 mg/dia por 4 dias) ou Clindamicina 300 mg 6/6h por 3 a 7 dias (alerta de diarreia/C. difficile). Reavaliar em até 3 dias."),
("Selecionar Azitromicina (ou Claritromicina) como 1ª linha ambulatorial em alérgicos, ou Clindamicina com alerta intestinal por escrito.",
 "Em alergia grave (anafilaxia, angioedema, urticária): Azitromicina ou Clindamicina (com alerta intestinal por escrito). Em alergia não grave: Cefalexina 500 mg 6/6h (ADA 2019)."),
('label:"Antibiótico - 1ª opção em alérgico",drugOrAgent:"Azitromicina 500 mg (ou Claritromicina 500 mg)",regimen:"Azitro: 1 comp. 24/24h por 3 a 5 dias | Claritro: 12/12h por 5 a 7 dias",notes:"Priorizado pelas diretrizes atuais da ADA pelo menor risco de colite por C. difficile."',
 'label:"Antibiótico - opção A (alergia grave)",drugOrAgent:"Azitromicina 500 mg",regimen:"500 mg no 1º dia + 250 mg 24/24h por mais 4 dias (ADA 2019)",notes:"Opção equivalente à Clindamicina na ADA 2019. Alerta: resistência bacteriana mais alta; orientar retorno se piorar."'),
('label:"Antibiótico - alternativa clássica",drugOrAgent:"Clindamicina 300 mg",regimen:"300 a 600 mg (1 a 2 cáps.) de 6/6h ou 8/8h por 5 a 7 dias"',
 'label:"Antibiótico - opção B (alergia grave)",drugOrAgent:"Clindamicina 300 mg",regimen:"300 mg 6/6h por 3 a 7 dias (ADA 2019); suspender 24h após resolução"'),
# 3. Alveolite: janela temporal e controle da codeína
('title:"Dor forte 3 a 5 dias após exodontia: Alveolite Seca vs. Infecção"', 'title:"Dor forte 2 a 4 dias após exodontia: Alveolite Seca vs. Infecção"'),
("Alveolite seca: início típico entre o 3º e o 5º dia,", "Alveolite seca: início típico 2 a 3 dias após a exodontia,"),
("(se dor refratária: Paracetamol 500 mg + Codeína 30 mg)", "(se dor refratária: Paracetamol 500 mg + Codeína 30 mg, em receita de controle especial)"),
('linkLabel:"ISBN 978-0-323-55221-9",url:"https://www.elsevier.com/books/contemporary-oral-and-maxillofacial-surgery/hupp/978-0-323-55221-9"',
 'linkLabel:"ISBN 978-85-951-5791-0",url:"https://books.google.com/books?isbn=9788595157910"'),
('Hupp JR, Ellis E, Tucker MR. Cirurgia Oral e Maxilofacial Contemporânea, 7ª ed. Elsevier",year:"2019"',
 'Hupp JR, Ellis E, Tucker MR. Cirurgia Oral e Maxilofacial Contemporânea, 7ª ed. Guanabara Koogan",year:"2021"'),
# 4. Endo: números sem fonte e referência correta
("Atravessa a cortical mandibular e eleva drasticamente a taxa de sucesso após NAI.",
 "Em ECR, a infiltração vestibular de Articaína após falha do NAI permitiu tratamento sem dor em 84% vs 32% com repetição do NAI (Kanaa 2012)."),
("A infiltração vestibular com Articaína 4% contorna essa falha pela alta difusão óssea do anel tiofeno.",
 "A infiltração vestibular suplementar com Articaína 4% aumenta o sucesso após falha do NAI (Kanaa 2012); a maior difusão óssea atribuída à molécula é hipótese mecanística."),
("remover totalmente a polpa coronária (pulpotomia limpa e selada) elimina mais de 90% da dor sem o risco",
 "remover totalmente a polpa coronária (pulpotomia limpa e selada) costuma aliviar a dor na maioria dos casos, sem o risco"),
('citation:"Efficacy of 4% Articaine Buccal Infiltration in Mandibular Molars with Symptomatic Irreversible Pulpitis. J Evid Based Dent Pract",year:"2022",linkLabel:"DOI: 10.1016/j.jebdp.2022.101712",url:"https://doi.org/10.1016/j.jebdp.2022.101712"}',
 'citation:"Kanaa MD, Whitworth JM, Meechan JG. Supplementary local anesthetic techniques after failure of inferior alveolar nerve block in irreversible pulpitis. J Endod",year:"2012",linkLabel:"DOI: 10.1016/j.joen.2011.12.006",url:"https://doi.org/10.1016/j.joen.2011.12.006"},{citation:"Almadhoon HW et al. 4% articaine buccal infiltration vs inferior alveolar nerve block in symptomatic irreversible pulpitis: systematic review and meta-analysis. J Evid Based Dent Pract",year:"2022",linkLabel:"DOI: 10.1016/j.jebdp.2022.101712",url:"https://doi.org/10.1016/j.jebdp.2022.101712"}'),
# 5. Dentística: afirmações sem suporte
('notes:"Evita fibrilas colágenas desprotegidas e derruba a sensibilidade ao mastigar."',
 'notes:"Metanálise não mostrou diferença de sensibilidade pós-operatória entre estratégias adesivas (Reis 2015): o que pesa é a técnica (não ressecar, evaporar solvente, vedar a caixa)."'),
('notes:"Resolve mais de 85% dos posteriores diretos com baixa tensão de contração."',
 'notes:"Opção de rotina para posteriores diretos; resina bulk-fill é alternativa conforme fabricante."'),
("Deixando o ácido apenas no esmalte e usando o monômero 10-MDP na dentina, a desmineralização e a infiltração ocorrem na mesma profundidade, selando os túbulos.",
 "Deixando o ácido apenas no esmalte e usando o monômero 10-MDP na dentina, a desmineralização e a infiltração tendem a ocorrer na mesma profundidade. Na clínica, porém, a estratégia adesiva isolada não muda o risco de sensibilidade (Reis 2015): adaptação da matriz, controle de umidade e evaporação do solvente pesam mais."),
('linkLabel:"DOI: 10.3290/j.jad.a43994",url:"https://doi.org/10.3290/j.jad.a43994"}',
 'linkLabel:"DOI: 10.3290/j.jad.a43994",url:"https://doi.org/10.3290/j.jad.a43994"},{citation:"Reis A et al. Does the adhesive strategy influence the post-operative sensitivity in adult patients with posterior resin composite restorations? Systematic review and meta-analysis. Dent Mater",year:"2015",linkLabel:"DOI: 10.1016/j.dental.2015.06.001",url:"https://doi.org/10.1016/j.dental.2015.06.001"}'),
('linkLabel:"ISBN 978-8541203067"', 'linkLabel:"ISBN [CONFERIR]"'),
# 6. Anestesia / calculadora
('id:"prilo_3_feli",name:"Prilocaína 3% + Felipressina 0,03 UI/mL",mgPerMl:30,mgPerCartridge:54,mgPerKgLimit:6,',
 'id:"prilo_3_feli",name:"Prilocaína 3% + Felipressina 0,03 UI/mL",mgPerMl:30,mgPerCartridge:54,mgPerKgLimit:4.5,'),
("priorizar Lidocaína 2% (FDA Categoria B).", "priorizar Lidocaína 2% (teto de 2 tubetes = julgamento clínico conservador, não limite de bula)."),
('Barroso WKS et al. Diretrizes Brasileiras de Hipertensão Arterial (SBC). Arq Bras Cardiol', 'Barroso WKS et al. Diretrizes Brasileiras de Hipertensão Arterial – 2020 (SBC). Arq Bras Cardiol'),
('Malamed SF. Manual de Anestesia Local (Handbook of Local Anesthesia), 7ª ed. Elsevier",year:"2020"', 'Malamed SF. Handbook of Local Anesthesia, 7ª ed. Elsevier/Mosby",year:"2019"'),
# 7. Decisão do Lucas (15/12): felipressina no cardiopata = 2 tubetes (bula Citocaína, cardiopata compensado)
('ne=3,Q="Teto coronariano conservador de Felipressina (máx. 3 tubetes / 0,162 UI)"', 'ne=2,Q="Teto conservador de Felipressina no cardiopata (máx. 2 tubetes / 0,108 UI, bula)"'),
("Teto estrito de 0,04 mg de epinefrina (ou 3 tubetes de felipressina).", "Teto estrito de 0,04 mg de epinefrina (ou 2 tubetes de felipressina)."),
("Máximo de 3 tubetes no cardiopata (0,162 UI)", "Máximo de 2 tubetes no cardiopata (0,108 UI)"),
("Prilocaína 3% + Felipressina (máx. 3 tubetes).", "Prilocaína 3% + Felipressina (máx. 2 tubetes)."),
("Prilocaína 3% + Felipressina (até 3 tubetes)", "Prilocaína 3% + Felipressina (até 2 tubetes se cardiopata)"),
]
for a,b in R:
    if b in s:
        print("JÁ APLICADA:", a[:60]); continue
    n = s.count(a)
    if n != 1:
        print("PULADA (%d ocorrências):" % n, a[:80]); falhas += 1; continue
    s = s.replace(a,b); ok += 1
open(p,'w',encoding='utf-8').write(s)
print("Aplicadas:", ok, "| Puladas:", falhas, "(ajuste à mão)")
