# Correções da seção 8: fichas clínicas, referências, calculadora e ilustrações

**Projeto:** plataforma de mentoria (nome de trabalho NaCadeira) · **Data:** 15/12/2026
**Status:** RASCUNHO. Todo o conteúdo clínico abaixo está sujeito a revisão por especialista (Lucas + docentes de Endo e Dentística) antes de qualquer uso real.

Legenda usada em cada item:
- **[E] Evidência:** o que a fonte conferida diz.
- **[J] Julgamento clínico:** escolha conservadora nossa, sem fonte que a imponha.
- **[?] Incerteza:** algo que não consegui confirmar ou que depende de decisão sua.

> Observação técnica: o repositório no GitHub só contém o site **compilado** (gh-pages). Os arquivos-fonte (`src/data/clinicalSheets.ts`, `src/utils/anestheticCalculator.ts`) estão só no seu computador. Apliquei as correções direto no bundle publicado (PR) e, na seção 7, listo as mesmas trocas para você aplicar no código-fonte. Se não aplicar no fonte, o próximo `npm run build` desfaz as correções.

---

## 1. Afirmação da ADA sobre Azitromicina vs. Clindamicina (Farmacologia)

**O que a ficha dizia:** a ADA "reposicionou a Azitromicina à frente da Clindamicina" em alérgicos à penicilina.

**[E] O que a diretriz realmente diz** (Lockhart et al., JADA 2019;150(11):906-921, [DOI 10.1016/j.adaj.2019.08.020](https://doi.org/10.1016/j.adaj.2019.08.020), texto completo no [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8270006/)):
- O handoff estava parcialmente errado: a diretriz **trata sim** dos esquemas em alérgicos (não só de quando prescrever). Mas **não coloca a Azitromicina à frente**.
- Alergia com histórico de anafilaxia, angioedema ou urticária: **Azitromicina** (500 mg no 1º dia + 250 mg/dia por 4 dias) **ou Clindamicina** (300 mg 4x/dia por 3 a 7 dias), lado a lado.
- Alergia sem esse histórico: **Cefalexina** 500 mg 4x/dia por 3 a 7 dias.
- Alertas: Clindamicina com risco de *C. difficile* mesmo em dose única (tarja preta FDA); Azitromicina com taxas de resistência mais altas.
- Antibiótico só com envolvimento sistêmico (febre, mal-estar) ou alto risco de progressão; pulpite irreversível e periodontite apical sintomática **não** levam antibiótico. Reavaliar em 3 dias e suspender 24 h após resolução.
- Primeira linha sem alergia: Amoxicilina 500 mg 3x/dia por 3 a 7 dias.

**Provável origem da confusão:** a declaração da AHA de 2021 sobre profilaxia de endocardite (Wilson et al., Circulation 2021;143:e963-e978, [DOI 10.1161/CIR.0000000000000969](https://doi.org/10.1161/CIR.0000000000000969)) deixou de recomendar a Clindamicina **para profilaxia**. Isso é profilaxia, não tratamento de infecção. [?] Confira a tabela de esquemas dessa declaração antes de citar.

**Correção aplicada na ficha:**
- Racional reescrito: ADA lista Azitromicina **ou** Clindamicina, sem hierarquia, cada uma com seu alerta; Cefalexina na alergia não grave.
- Esquemas alinhados à ADA: Azitro 500 mg D1 + 250 mg D2-D5; Clinda 300 mg 6/6h por 3 a 7 dias.
- Removidos da tabela: Claritromicina e Clindamicina 600 mg 8/8h (não constam na ADA).
- **[J]** Se você preferir manter Azitro 500 mg/dia por 3 dias (esquema comum no Brasil), cite Andrade como fonte desse esquema, não a ADA.

**Revisão restante da ficha de Farmacologia:**
- **[J]** Dipirona 500 mg a 1 g 6/6h + Ibuprofeno 400 a 600 mg 8/8h por até 3 dias é coerente com a diretriz de dor aguda da ADA 2024 (AINE ± paracetamol como 1ª linha; opioide só se insuficiente). Ref: Carrasco-Labra et al., JADA 2024;155(2):102-117, [DOI 10.1016/j.adaj.2023.10.009](https://doi.org/10.1016/j.adaj.2023.10.009). A dipirona não existe nos EUA, então a associação dipirona + ibuprofeno é prática brasileira (Andrade), não recomendação da ADA.
- **[J] Sugestão:** acrescentar contraindicações do AINE: anticoagulado, asma sensível a AINE, gestação (principalmente a partir de 20 semanas) e DRC. Acrescentar o alerta de agranulocitose da dipirona.

---

## 2. Conferência de ISBNs, DOIs e links

| Ficha | Referência | Resultado |
|---|---|---|
| Anestesia | Malamed, Handbook of Local Anesthesia, 7ª ed., ISBN 978-0-323-58207-0 | **[E] Confere** (Elsevier/Mosby, 2019). Ficha dizia 2020 e "Manual de Anestesia Local", então corrigi título/ano. **Existe 8ª ed. (jul/2026, ISBN 978-0-443-27843-3):** [?] conferir se os limites mudaram e migrar a citação. |
| Anestesia | Barroso et al., Diretrizes Brasileiras de Hipertensão, DOI 10.36660/abc.20201238 | **[E] Confere** (PMID 33909761). Título oficial é "...– 2020", publicado em 2021. Ajustei o título. |
| Farmaco | Lockhart et al., ADA 2019, DOI 10.1016/j.adaj.2019.08.020 | **[E] Confere** (PMID 31668170). |
| Farmaco | Andrade, Terapêutica Medicamentosa em Odontologia, 3ª ed., ISBN 978-85-367-0214-8 | **[E] Confere** (Artes Médicas, 2014, impresso; o digital é 978-85-367-0213-1). |
| Cirurgia | Blum IR, IJOMS 2002, DOI 10.1054/ijom.2002.0263 | **[E] Confere** (PMID 12190139; 31(3):309-17). |
| Cirurgia | Hupp, ISBN 978-0-323-55221-9 | **Inconsistente:** o ISBN é da edição em inglês (2018/2019), mas a ficha citava o título em português. Troquei para a edição brasileira: Guanabara Koogan, 2021, **ISBN 978-85-951-5791-0** ([Minha Biblioteca](https://minhabiblioteca.com.br/catalogo/livro/98800/cirurgia-oral-e-maxilofacial-contempor-nea)). |
| Endo | AAE Position Statement 2017, DOI 10.1016/j.joen.2017.08.015 | **[E] Confere** (PMID 28844223; 43(9):1409-13). |
| Endo | "Efficacy of 4% articaine…", JEBDP 2022, DOI 10.1016/j.jebdp.2022.101712 | **DOI confere** (Almadhoon et al., PMID 35718426), mas **o estudo não sustenta a afirmação da ficha**. Ele compara infiltração vestibular **isolada** vs. NAI, não infiltração **suplementar após falha** do NAI. Mantive com o título correto e acrescentei a fonte adequada: **Kanaa et al., J Endod 2012;38(4):421-5, [DOI 10.1016/j.joen.2011.12.006](https://doi.org/10.1016/j.joen.2011.12.006)** (ECR: suplementar com articaína vestibular deu 84% de tratamento sem dor vs. 32% com repetição do NAI). |
| Endo | Cohen's Pathways of the Pulp, 12ª ed., ISBN 978-0-323-67303-7 | **[E] Confere** (Elsevier, out/2020). |
| Dentística | Van Meerbeek et al., J Adhes Dent 2020, DOI 10.3290/j.jad.a43994 | **[E] Confere** (PMID 32030373; 22(1):7-34). É um *opinion paper*, não uma revisão sistemática. |
| Dentística | Baratieri, Odontologia Restauradora: Fundamentos e Possibilidades, 2ª ed., ISBN 978-85-412-0306-7 | **[?] Não consegui confirmar** (lojas bloqueiam acesso automático). Deixei "ISBN [CONFERIR]" no site. Confira na ficha catalográfica do seu exemplar. |

Links: os de livros apontam para Google Books ou Elsevier e servem como atalho, não como prova. Os DOIs acima foram conferidos no PubMed.

---

## 3. Calculadora: limites contra Malamed/bula + bateria de testes

### 3.1 Tabela de limites (por tubete de 1,8 mL)

| Sal | Calculadora (antes) | Malamed 7ª ed.* | Bula brasileira conferida | Situação |
|---|---|---|---|---|
| Lidocaína 2% + epi | 4,4 mg/kg; teto 300 mg | 7,0 mg/kg; 500 mg | Alphacaine (DFL): 4,4 mg/kg, sem teto absoluto ([bula](https://drconsulta.com/conteudo/alphacaina-bula/)) | **[J] OK** (mais conservador que Malamed) |
| Articaína 4% + epi | 7,0 mg/kg; 500 mg | 7,0 mg/kg; 500 mg | [?] não conferida | OK; [?] conferir bula |
| Mepivacaína 2% + epi / 3% sem vaso | 4,4 mg/kg; 300 mg | 6,6 mg/kg; 400 mg | [?] não conferida | **[J] OK** (conservador) |
| **Prilocaína 3% + felipressina** | **6,0 mg/kg; 400 mg** | 8,0 mg/kg; 600 mg | **Citocaína (Cristália) e Citanest/Prilonest: 4,5 mg/kg; 400 mg** ([bula Cristália](https://cristalia.com.br/produto/253/bula-profissional), [bula Citanest](https://drconsulta.com/conteudo/citanest-bula/)) | **CORRIGIDO para 4,5 mg/kg.** A calculadora passava da bula brasileira (70 kg: 7 tubetes → agora 5). |
| Bupivacaína 0,5% + epi | 1,3 mg/kg; 90 mg | 90 mg (EUA) | [?] não conferida | OK |
| Epinefrina, saudável | 0,2 mg/sessão | 0,2 mg | Alphacaine: 0,2 mg | **[E] OK** |
| Epinefrina, cardiopata | 0,04 mg/sessão | 0,04 mg (DCV significativa, ASA III/IV) | Alphacaine: 0,04 mg em pacientes "sensíveis" | **[E] OK**, mas veja 3.2 |

*Valores de Malamed citados de memória da 7ª ed. **[?] Conferir na tabela do livro (e na 8ª ed.)** antes de publicar. É o item mais importante a validar pessoalmente.

### 3.2 Pontos que dependem de você
1. **Felipressina no cardiopata ("máx. 3 tubetes"):** as bulas brasileiras são internamente inconsistentes. A Citocaína diz "cardiopatas compensados: até 2 carpules" e também "ASA III/IV: felipressina 0,27 UI (até 5 carpules)". O Citanest/Prilonest só traz 0,27 UI = 5 carpules. Nosso "3" ficava no meio, sem fonte. **DECIDIDO (Lucas, 15/12): 2 tubetes**, o valor mais conservador da bula. Aplicado na calculadora e na ficha.
2. **Teto de 0,04 mg para todo "hipertenso ou cardiopata controlado":** Malamed aplica esse teto a DCV significativa (ASA III/IV). Hipertenso controlado ASA II tecnicamente cabe no limite padrão. **[J] Mantive o teto conservador**, mas o texto deve dizer que é escolha conservadora.
3. **Gestante, "teto de 2 tubetes":** não é limite de bula nem de Malamed. **[J]** É julgamento conservador. Troquei o rótulo "FDA Categoria B" (o FDA abandonou as letras em 2015) por "julgamento clínico conservador". A bula da Xylestesin ainda traz "categoria B" no padrão Anvisa.
4. **Prilocaína + paracetamol:** as bulas de Citocaína e Citanest dizem que usuários de paracetamol/fenacetina **não devem** usar o produto (risco de metemoglobinemia). As fichas recomendam prilocaína para quem usa propranolol e prescrevem paracetamol + codeína na alveolite. **[?] Decidir** se o alerta entra na calculadora.
5. **Perfis mutuamente exclusivos:** um paciente gestante **e** alérgico a sulfito, ou cardiopata **e** em uso de propranolol, só pode marcar um perfil. **[J] Recomendo** passar para checkboxes combináveis (regra: vale a trava mais restritiva). Mudança de código, fica para o fonte.
6. **Propranolol:** a calculadora **bloqueia** a epinefrina. A literatura (Malamed) fala em **limitar** a dose (próximo a 0,04 mg) e monitorar PA, não em contraindicação absoluta. **[J]** Bloquear é conservador e aceitável no MVP, mas o texto deve dizer "evitar" e não "contraindicado".
7. **Ficha do hipertenso × calculadora:** a ficha diz "Mepivacaína 3% sem vaso: 1 a 2 tubetes", enquanto a calculadora libera 5 para 70 kg no perfil cardiopata. Uma coisa é recomendação clínica, a outra é dose máxima. **[J]** Deixar isso explícito na tela.

### 3.3 Bateria de testes (rodada no código publicado, após a correção)

| Peso | Sal | Perfil | Resultado | Esperado / comentário |
|---|---|---|---|---|
| 70 | Lido 2% 1:100k | Saudável | 8 tub. (teto 300 mg) | OK |
| 70 | Arti 4% 1:100k | Saudável | 6 tub. (490 mg) | OK |
| 70 | Arti 4% 1:200k | Saudável | 6 tub. | OK |
| 70 | Mepi 3% s/ vaso | Saudável | 5 tub. (300 mg) | OK |
| 70 | Prilo 3% feli | Saudável | **5 tub. (315 mg)** | Corrigido (antes 7) |
| 70 | Bupi 0,5% | Saudável | 10 tub. (90 mg) | OK pela regra; [J] clinicamente raro |
| 50 | Lido 2% | Saudável | 6 tub. (220 mg) | OK |
| 40 | Arti 4% | Saudável | 3 tub. (280 mg) | OK |
| 30 | Lido 2% | Saudável | 3 tub. | OK (limite inferior liberado) |
| 29,9 / 0 / −70 / vazio | Lido 2% | Saudável | Trava pediátrica | OK (valores inválidos caem na trava) |
| 120 / 200 | Lido / Arti | Saudável | 8 / 6 tub. (teto absoluto) | OK |
| 70 | Lido 2% 1:100k | Cardiopata | 2 tub. (0,036 mg) | OK |
| 70 | Arti 1:200k | Cardiopata | 4 tub. (0,036 mg) | OK |
| 70 | Prilo feli | Cardiopata | **2 tub.** | Decidido (3.2.1) |
| 70 / 35 | Mepi 3% | Cardiopata | 5 / 2 tub. | OK pela regra; ver 3.2.7 |
| 70 | Lido 2% | Propranolol | Bloqueado | OK ([J] conservador) |
| 70 | Prilo / Mepi 3% | Propranolol | 5 / 5 tub. | OK |
| 60 | Lido 2% | Gestante | 2 tub. (ok) | OK ([J]) |
| 60 | Arti / Mepi 3% | Gestante | 2 tub. (aviso) | OK |
| 60 | Prilo / Bupi | Gestante | Bloqueado | OK (bula: felipressina contraindicada na gestação) |
| 70 | Lido 2% | Sulfito | Bloqueado | OK |
| 70 | Prilo / Mepi 3% | Sulfito | 5 / 5 tub. | OK (sem bissulfito) |
| 70 | Mepi 3% | PA ≥ 180x110 | Bloqueado | OK |
| 20 | Lido | PA ≥ 180x110 | Trava pediátrica | OK (trava de peso vem antes) |

Sugestão para o fonte: transformar esta tabela em teste automatizado (`vitest`) de `anestheticCalculator.ts`. Assim, qualquer mudança de limite quebra o teste.

---

## 4. Revisão das 5 fichas (doses e condutas)

### Anestesia: hipertenso/cardiopata
- **[E]** O teto de 0,04 mg de epinefrina (2 tubetes 1:100.000 ou 4 de 1:200.000) confere com Malamed e com a bula Alphacaine.
- **[J]** As faixas de PA (≤159x99 liberado; 160-179 enxuto; ≥180x110 suspender) são coerentes com protocolos brasileiros (ex.: [protocolo municipal de Jundiaí](https://jundiai.sp.gov.br/saude/wp-content/uploads/sites/17/2023/07/atendimento-odontologico-a-pacientes-cardiopatas.pdf)). Malamed usa outras faixas (≥200/115 sem eletivo). Escolha conservadora, ok.
- Felipressina no cardiopata: **2 tubetes** (decidido, ver 3.2.1).
- **[J]** "Articaína 1:200.000 como 1ª escolha para margem maior": razoável, mas é opinião. Marcar como tal.

### Farmacologia: alérgico à penicilina
Ver item 1 (corrigido).

### Cirurgia: alveolite
- **Erro "cureta de Lucas":** corrigido no site.
- **[E]** Início da dor: a Cochrane (Daly et al. 2022, [DOI 10.1002/14651858.CD006968.pub3](https://doi.org/10.1002/14651858.CD006968.pub3)) descreve dor intensa **2 a 3 dias** após a exodontia. A ficha dizia 3 a 5. **Corrigido** (título e triagem).
- **[E]** A mesma Cochrane: evidência de certeza muito baixa para tratamentos locais; Alvogyl (fórmula antiga) teve menos dor no 7º dia que OZE. A clorexidina tem evidência moderada na **prevenção**, não no tratamento. **[J]** Manter o bochecho de CHX como medida complementar, sem prometer efeito terapêutico. Sugiro acrescentar a Cochrane às referências.
- **[J]** Irrigação de 20 a 40 mL de soro morno e "não curetar": conduta clássica (Blum 2002), sem ECR que a imponha.
- **Codeína:** acrescentei "em receita de controle especial". **[?]** Confirmar o enquadramento (Portaria 344/98, lista A2 adendo/C1) e a via exigida.
- **[?]** Paracetamol + prilocaína: ver 3.2.4.

### Endodontia: pulpite irreversível
- **[E]** A suplementação vestibular com articaína após falha do NAI é sustentada por Kanaa 2012 (84% vs. 32%). O texto antigo ("eleva drasticamente") virou o número com fonte.
- **[?]** "Anel tiofeno com alta difusão óssea": é hipótese mecanística, não fato. Marquei como hipótese.
- **[?]** "Pulpotomia elimina >90% da dor": **sem fonte**. Troquei por "costuma aliviar a dor na maioria dos casos". O docente de Endo deve trazer a referência, se quiser o número.
- **[E]** "Zero antibiótico na pulpite irreversível": confere com ADA 2019 e AAE 2017.
- **[J]** NaOCl 2,5% para hemostasia, 5 min, CIV 3-4 mm: prática aceita. Validar com o docente de Endo.

### Dentística: Classe II
- **[E]** Metanálise (Reis et al., Dent Mater 2015, [DOI 10.1016/j.dental.2015.06.001](https://doi.org/10.1016/j.dental.2015.06.001)): a estratégia adesiva (condicionamento total vs. autocondicionante) **não muda** risco nem intensidade da sensibilidade pós-operatória em posteriores. A ficha afirmava que o adesivo 10-MDP "derruba a sensibilidade". **Corrigido**, e a referência foi acrescentada.
- **[E]** Condicionamento seletivo do esmalte + autocondicionante é a via preferida em Van Meerbeek 2020 (opinion paper). Ok como recomendação.
- Removido "resolve mais de 85% dos posteriores" (sem fonte).
- **[J]** Forro de CIV só quando faltam menos de 0,5 mm até a polpa, incrementos de 2 mm e 20 s de fotoativação: depende do fabricante. Validar com o docente de Dentística.

---

## 5. Checklist de anatomia das ilustrações (IA)

| Imagem | Problema encontrado | Ação |
|---|---|---|
| **endo.jpg** | 1) Corte vestíbulo-lingual de molar inferior mostra **duas raízes divergentes**. Nesse plano, o molar inferior mostra uma raiz (as raízes mesial e distal só aparecem no corte mésio-distal). 2) Grampo e lençol de borracha **já instalados** enquanto se faz a infiltração: sequência invertida (anestesia vem antes do isolamento). | **Refazer** |
| **dentistica.jpg** | 1) O anel separador abraça o dente vizinho em vez de apoiar as pontas nas ameias da caixa proximal. 2) Não há isolamento absoluto, embora a ficha o exija. 3) A cunha aparece só como um cabo: conferir se está na ameia cervical, abaixo do ponto de contato. | **Refazer ou corrigir** |
| **cirurgia.jpg** | Alvéolo de molar desenhado como **uma única cavidade em U**, sem septo inter-radicular, enquanto os vizinhos têm 2 raízes. A agulha de ponta romba curva para irrigação está correta. | **Corrigir** (ou trocar por pré-molar unirradicular) |
| **anestesia.jpg** | Seringa carpule sem arpão visível na ponta do êmbolo (a ficha fala em aspiração). Tubetes com "tampas" coloridas nas duas pontas: o tubete real tem rolha de borracha de um lado e tampa metálica com diafragma do outro. | **Ajuste fino** (opcional) |
| **farmaco.jpg** | A molécula parece um núcleo beta-lactâmico, mas é esquemática e quimicamente incorreta (sem enxofre no anel de 5 membros, ligações aleatórias). Um professor de farmacologia vai notar. | **Trocar** por ícone abstrato ou pela estrutura correta da penicilina |

Checklist para qualquer nova ilustração: (1) plano de corte coerente com o número de raízes; (2) sequência clínica coerente com a ficha (anestesia → isolamento → preparo); (3) instrumental na posição real (agulha, cunha, anel, grampo); (4) nenhum texto ou marca embutidos; (5) revisão por um docente da área antes do uso comercial.

---

## 6. O que foi aplicado no site (PR) e o que ficou de fora

**Aplicado** (25 trocas de texto/dado no bundle publicado, todas verificadas como ocorrência única):
- "cureta de Lucas" → "cureta"
- Ficha de Farmacologia: racional, resumo, fluxo, checklist e tabela alinhados à ADA 2019
- Alveolite: 2 a 4 dias; codeína com receita de controle especial; Hupp com ISBN brasileiro
- Endo: Kanaa 2012 acrescentado; números sem fonte removidos; JEBDP com título real
- Dentística: Reis 2015 acrescentado; afirmações sem fonte reescritas; Baratieri "[CONFERIR]"
- Calculadora: prilocaína 6 → **4,5 mg/kg** (bula); "FDA Categoria B" removido
- Referências: Malamed (título/ano) e SBC (título)
- Felipressina no cardiopata: 3 → **2 tubetes** (decisão do Lucas, 15/12)
- Teste: o site carrega sem erros no navegador e a ficha de Farmacologia mostra o novo texto

**Fora do PR** (dependem de decisão sua ou de outra frente):
- Alerta prilocaína × paracetamol (3.2.4) e perfis combináveis (3.2.5)
- **Preço na landing** (R$ 597 → 897 ou ocultar): faz parte da decisão de preço, que é a tarefa (2). Não mexi.
- Promessas do hero ("valor de 1 restauração/mês", "12 encontros"): idem
- Ilustrações: precisam ser regeradas
- Autoria/CRO [DEFINIR]

---

## 7. Trocas para aplicar no código-fonte (`src/`)

Aplique em `src/data/clinicalSheets.ts` e `src/utils/anestheticCalculator.ts` as mesmas trocas da seção 6. O texto exato de cada troca (antes → depois) está no PR, no arquivo `docs/correcoes-secao8.md`, e no script `docs/patch-secao8.py`. Esse script roda sobre o fonte também, desde que o texto esteja idêntico ao do bundle (é o caso das strings, porque o Vite não altera literais). Comando:

```
python docs/patch-secao8.py src/data/clinicalSheets.ts
```

O script recusa qualquer troca que não encontre exatamente uma vez. No fonte, algumas trocas vão falhar de propósito (as da calculadora estão em outro arquivo, e no TS o número pode estar escrito como `6` ou `6.0`). Ajuste essas à mão.
