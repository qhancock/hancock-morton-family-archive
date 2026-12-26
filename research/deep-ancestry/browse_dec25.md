# Deep-ancestry line — browser-assisted verification of Quebec/French and Alsatian generations (25 Dec 2026)

**Session:** browser research agent, real Chrome via `browse` (session `quiet-falcon-255`), run alongside the Boyer re-pass.
**Scope:** verify/contradict the low-confidence WikiTree-derived generations in `research/deep-ancestry/dossier.md` §3 using original-source-derived databases accessible in the browser: **Fichier Origine** (Fédération québécoise des sociétés de généalogie / Fédération française de généalogie), **Geneanet** public trees, and the **Archives du Bas-Rhin** viewer. The Nunnold / Marshall / Boyer / Mackin findings are in `research/boyer/browse_dec25.md`.
**What was written:** only `research/deep-ancestry/browse_dec25.md`, `research/deep-ancestry/browse_dec25_findings.json`, and captures/extracts under `research/deep-ancestry/evidence_browse/`. No existing file was modified.

**Methods and limits**
- Fichier Origine fiches were read directly at `https://www.fichierorigine.com/fr/repertoire/<slug>` after searching the repertoire by surname (the site's search form was used). Each fiche is a research file compiled from original acts by named researchers, citing DGFQ (Jetté, *Dictionnaire généalogique des familles du Québec*), DGFC, etc. **I viewed the fiche pages (transcriptions), not the original act images.** Confidence is therefore "verified against Fichier Origine", not "verified against the original register".
- Geneanet pages are member trees (derivative); used only where two trees agree and where they cite Archives du Bas-Rhin état civil.
- FamilySearch image pages are behind sign-in (tested with `ark:/61903/3:1:3QSQ-G993-F9SP-J` → `ident.familysearch.org` login), so no Quebec register image could be opened.
- No purchases; PRDH, Drouin, Archion and Ancestry images not accessed.

---

## 1. Fichier Origine — twelve immigrant fiches verified

Source pages and verbatim extracts: `evidence_browse/fichier_origine_extracts.txt`. Screenshot of one fiche page: `evidence_browse/fichier_origine_16005_etienne_boyer.png`.

| Fiche | Immigrant | Origin (fiche) | Bapt./birth; death (fiche) | Arrival / occupation | Spouse, marriage (fiche) | Parents named on fiche | New vs dossier |
|---|---|---|---|---|---|---|---|
| **16005** | BOYER / LAFONTAINE / LE BOUVIER, Étienne | Fontaine-Milon, 49139, Maine-et-Loire (now Mazé-Milon) | b. c.1636; d. Québec (Hôtel-Dieu) 3 Oct 1700 | 1665; soldier, rég. Carignan-Salières, cie de La Fouille | Marie-Thérèse VIEL, 26 Oct 1671, Québec (Notre-Dame) | **Claude LE BOUVIER** (boucher) & **Sébastienne RAVENEAU** | Confirms dossier; adds siblings and the maternal grandparents **Gilles Raveneau & Marguerite Françoys** (Sébastienne b. 3 Apr 1597, s. 9 Nov 1639; Gilles b. 26 Feb 1600; Élisabeth b. 28 Oct 1602); father buried 20 Nov 1637. DGFQ p. 161; DGFC vol.1 p.84, vol.2 p.443. |
| **244071** | VIEL, Marie-Thérèse | Rouen (St-Cande-le-Vieux), 76540, Seine-Maritime | bapt. 4 Apr 1650; d. **after 27 Aug 1699** | 1671; Fille du roi | Étienne Boyer dit Lafontaine, 26 Oct 1671, Québec (ND) | **Charles VIEL** & **Marguerite Lechevalier**; parents m. 29 Nov 1646, Rouen (St-Herbland); banns 29 Sep 1646 | Confirms dossier; **paternal and maternal grandparents "ne sont pas mentionnés"**; death date differs from Jetté's "after 28 Jul 1710" (see conflicts). Eight siblings baptized at St-Cande-le-Vieux 1648–1661. |
| **370013** | CELLES (DE) / SCELLES / DUCLOS, Gabriel | Nonant (St-Martin), 14465, Calvados | b. c.1623; d. Montréal 15 Dec 1671 | 1646; écuyer | Barbe Poisson, 19 Nov 1651, Montréal (ND); contract 9 Nov 1651, notary Lambert Closse | **Jean SCELLES** (écuyer) & **Colette Pagnot** | Confirms dossier; **paternal grandfather Jacques Scelles**; siblings Alliet b. 23 Jul 1606, Raphaël b. 22 Jun 1615, Claude b. 20 Oct 1627, Roulland b. 9 Dec 1629. Mother also called "Colette Roquer ou Roquet" in 1651. DGFQ p. 212. |
| **243353** | POISSON, Barbe | Mortagne-au-Perche, 61293, Orne | b. c.1631; d. Montréal 7 Jan 1711 | 1648; migrant | (1) Léonard Lucos dit Barbot, 12 Oct 1648, Montréal (ND) | **Jean POISSON** & **Barbe Broust**; parents m. 23 Apr 1611, Mortagne-au-Perche (St-Jean et St-Malo) | Confirms dossier. Siblings: Antoine b. 3 Apr 1612; Michel b. 24 Feb 1615; Jean (pioneer) b. 3 Oct 1618; Mathurine b. c.1620; Pierre b. 11 Apr 1622. Father buried 22 Jun 1650; mother buried 9 Sep 1654. DGFQ p. 932. |
| **243354** | POISSON, Jean (the son) | Mortagne-au-Perche (St-Jean et St-Malo) | bapt. 3 Oct 1618; d. Québec 18 Aug 1652 | 1637; arrived with wife | Jacqueline Chamboy, 8 May 1644, Mortagne (St-Jean) | **Jean POISSON** & **Barbe Broust** | Confirms son's parentage; **does not name the parents of Jean Poisson the father or of Barbe Broust** (the dossier's LOW-confidence Jean Poisson/Piette Thienotte and Jacques Broust/Jeanne Souefve remain unverified). |
| **241455** | EMERY / CODERRE, Antoine (Thony) | Sarrazac (St-Hilaire), 24522, Dordogne | bapt. 6 Aug 1643; d. Contrecoeur 1715 | 1665; soldier, rég. Carignan-Salières, cie de Contrecoeur | (1) Marie Devault/Desvaux, 13 Apr 1674, Contrecoeur (cm Antoine Adhémar) | **Mégny EMERY** & **Marguerite Pasquau** | Confirms dossier (gen 12). Family lived at hamlet Le Couderc, Sarrazac; siblings Pierre b. 30 Jul 1628, Françoise b. 8 Feb 1632, Ozay b. 10 May 1637, Geoffroy b. 17 Jun 1640. DGFQ p. 403. (Fiche lists the 1674 marriage only.) |
| **243904** | TESSIER / LAVIGNE, Urbain | Breil (Notre-Dame), 49044, Maine-et-Loire | bapt. 10 Feb 1626; d. Montréal 21 Mar 1689 | 1648; scieur de long | Marie Archambault, 28 Sep 1648, Québec (ND) | **Arthur TESSIER** (charpentier) & **Jeanne Mesme** (buried Château-la-Vallière 13 Mar 1648) | **NEW generation (gen 14):** parents of Urbain Tessier (father of Agnès Tessier, wife of Guillaume Richard). DGFQ p. 1066. |
| **243774** | SEGUIN / LADÉROUTE, François | St-Aubin-en-Bray (Notre-Dame-et-St-Aubin), 60567, Oise | bapt. 4 Jul 1644; d. **Montréal 9 May 1704** | 1665; soldier, rég. Carignan-Salières, cie de Saint-Ours | Jeanne Petit, 31 Oct 1672, Boucherville | **Laurent SEGUIN** & **Marie Massieu**; parents m. 14 Jul 1643, Cuigy-en-Bray (Oise) | Confirms dossier; adds that **Laurent Seguin (son of Pierre & Françoise Demeslier)** was b. c.1626 Hodenc-en-Bray, buried at 80 on 22 Nov 1706, and **Marie Massieu (daughter of Adrien & Louise Landry)** was buried at 58 on 12 Feb 1677; siblings listed. Death date differs from dossier's c.1701. DGFQ p. 1041. |
| **300048** | SAUVAGE, Jacques | Paris, 75056, Seine | b. c.1655; d. between 1697 and 1703 | 1676; migrant | Marie-Catherine Jean, 10 Jan 1690, Champlain | father **Jacques** (cordonnier; residing St-Sauveur, Paris), mother **Marie Sajot**; parents m. by contract 29 Nov 1638, Me Camuset, Paris | **Corrects/extends dossier:** paternal grandparents **Claude Sauvage** (tailleur d'habits) & **Thomasse Groult** of Rueil near Meulan; maternal grandparents **Allot Sajot** & **Jeanne Dubourg** of Paris. Mother is given as **Marie Sajot**, not "Marie Fageau" as in the WikiTree block. DGFQ p. 1036. |
| **350142** | YOU / LA DÉCOUVERTE, Pierre | La Rochelle (St-Sauveur), 17300, Charente-Maritime | b. c.1655; d. **Montréal (Notre-Dame) 28 Aug 1718** | 1677; sergeant of the Québec garrison | Marie-Madeleine Just, 19 Apr 1697, Montréal (ND) | **Pierre YOU** (maçon et tailleur de pierre) & **Renée Turcot**; parents m. 15 Jan 1647, La Rochelle (Ste-Marguerite), contract 11 Nov 1646 | **NEW generations (gen 13–14):** father Pierre You native of **St-Denis-la-Chevasse (Vendée)**, buried at 62 on 29 Jul 1675 La Rochelle (St-Sauveur); **paternal grandparents André You (laboureur) & Suzanne Bonnin**; **maternal grandparents Vincent Turcot (maître filassier, buried 1643) & Renée Robert**. Siblings Nicolas b. 1669, Geneviève b. 1673, Anne, Jeanne, Renée, Catherine (with spouses). Death place is Montréal, not La Rochelle. DGFQ p. 1136; DCB vol.2 p.702-705. |
| **241693** | GASTEAU / GATEAU, Jean | Clermont (St-Lambert), now Clermont-Créans, 72084, Sarthe | bapt. 7 Oct 1627; d. Montréal 3 Feb 1687 | 1653; engagé (contract La Fausse, La Flèche, 30 Apr 1653) | Charlotte de Coppequesne, 10 Jan 1667, Montréal (ND) | **Mathurin GATEAU** & **Renée Lefebvre** | **NEW but NOT proof for Catherine Gateau:** this is Jean Gateau, son of Mathurin Gateau & Renée Lefebvre (siblings Renée b. 1619, Michel b. 1623). The dossier's Catherine Gateau (b. c.1651), wife of Vivien Jean, is not placed by this fiche; that she was another child of Mathurin Gateau & Renée Lefebvre is a **hypothesis only (LOW)**. DGFQ p. 469. |
| **22026** | POLEAU / PAULO / POLO, Catherine | La Rochelle, 17300, Charente-Maritime | b. c.1645; d. Montréal (ND) 16 Apr 1721 | 1663; Fille du roi | Étienne CAMPEAU, 26 Nov 1663, Montréal (ND); contract 13 Nov 1663, notary Bénigne Basset | **Pierre POLEAU** & **Renée Courtetelle** | **NEW parents (gen 13) of Catherine Paulo**, wife of Étienne Campeau and ancestress of the Campeau/Casse line. Sister Françoise b. 23 Jun 1644 La Rochelle (Ste-Marguerite). DGFC vol.1 p.101. |

### What these fiches change in the deep-ancestry dossier

- **Confirmed against Fichier Origine (was WikiTree-only or single-source):** Étienne Boyer's parents and maternal grandparents; Marie-Thérèse Viel's parents; Gabriel Celles's parents and paternal grandfather; Barbe Poisson's parents and their 1611 marriage; Antoine Émery's parents; François Seguin's parents and grandparents; the Poisson children's baptisms.
- **New verified parent/grandparent generations:**
  - **Urbain Tessier dit Lavigne → Arthur Tessier & Jeanne Mesme** (gen 14).
  - **Jacques Sauvage → Jacques Sauvage (cordonnier) & Marie Sajot → Claude Sauvage & Thomasse Groult; Allot Sajot & Jeanne Dubourg** (gen 13–14 verified; mother corrected from "Marie Fageau").
  - **Pierre You de La Découverte → Pierre You (maçon) & Renée Turcot → André You & Suzanne Bonnin; Vincent Turcot & Renée Robert** (gen 13–14 verified).
  - **Catherine Paulo → Pierre Poleau & Renée Courtetelle** (gen 13 verified).
- **Still open / not in Fichier Origine:** parents of Jean Poisson the elder and of Barbe Broust; parents of Charles Viel and Marguerite Lechevalier (fiche says grandparents "not mentioned"); parents of Claude Le Bouvier and of Sébastienne Raveneau's mother's parents beyond Gilles Raveneau & Marguerite Françoys (Gilles's own parents not given); parents of Jean Gabriel Lamoureux and Marie Madeleine de Vienne — **no Fichier Origine fiche was found for Pierre Lamoureux dit Saint-Germain, Jean Gabriel Lamoureux, Marie Madeleine de Vienne, Guillaume Richard dit Lafleur, Jean Richard/Anne Meusnier, Pierre Favreau, or Marie Benoît** (searches under Lamoureux, Richard, Favreau, Vienne, Meusnier returned other people only).
- **Also searched with no relevant fiche:** Lechevalier / Le Chevallier, Meusnier, Broust, Massieu, Catin, Gaudreau, Gateau (only Jean), Petit (no Jean Petit/Jeanne Gaudreau), Sauvage (only Jacques), Jean (no Vivien Jean), You (only Pierre).

---

## 2. Conflicts / corrections to the dossier arising from Fichier Origine

| ID | Subject | Dossier value | Fichier Origine value | Handling |
|---|---|---|---|---|
| D1 | Death of Marie-Thérèse Viel | "after 28 Jul 1710" (Jetté via WikiTree) | "Après le 27-08-1699" | Record both; FO is the more recent research file; mark unresolved. |
| D2 | Death of François Seguin | c.1701 | Montréal 9 May 1704 | Prefer FO; note WikiTree c.1701. |
| D3 | Death place of Pierre You | La Rochelle, Saint-Sauveur, Aunis (WikiTree) | Montréal (Notre-Dame) 28 Aug 1718 | Prefer FO (DGFQ/DCB based); note the discrepancy. |
| D4 | Mother of Jacques Sauvage | "Marie Fageau" (WikiTree Goder-31 block) | "Marie Sajot", m. by contract 29 Nov 1638 (Me Camuset, Paris); grandparents Allot Sajot & Jeanne Dubourg | Prefer FO; "Fageau" looks like a garbling of Sajot. |
| D5 | Antoine Émery's marriages | m. (1) Marie Devault 13 Apr 1674; (2) Marie-Anne Favreau 5 Jun 1688 contract | Fiche lists only (1) Marie Devault/Desvaux, 13 Apr 1674, Contrecoeur (cm Antoine Adhémar) | Consistent; FO simply omits the second marriage. |
| D6 | Parents of Catherine Gateau (wife of Vivien Jean) | not stated in dossier | Jean Gateau (b. 1627) is son of **Mathurin Gateau & Renée Lefebvre**; Catherine is not mentioned in his fiche | Do NOT attach Catherine as daughter without a record; record Mathurin Gateau & Renée Lefebvre only as **possible** parents of Catherine Gateau (LOW). |
| D7 | Jean Poisson the father's parents; Barbe Broust's parents | LOW hypotheses (Jean Poisson/Piette Thienotte; Jacques Broust/Jeanne Souefve) | Not in Fichier Origine; Barbe Poisson's fiche gives her father buried 22 Jun 1650 and mother 9 Sep 1654 | Unchanged; still LOW. |
| D8 | Death of Agnès Richard / François Goder; Nicolas Campeau dates; etc. | — | Not covered by any fiche found | Unchanged. |

---

## 3. Wingen (Bas-Rhin, Alsace) — Marsal / Schantz / Dentzel line (Geneanet trees, derivative)

The dossier's wall "parents of François Charles Marsal" is broken in **two independent Geneanet trees** (Christian KIEFER "kiefer" and Didier OTT "dott"), which agree and cite the Wingen état civil (Archives du Bas-Rhin, Adeloch). Both pages were viewed; screenshots saved.

- **François Charles MARSAL** — https://gw.geneanet.org/kiefer?lang=en&n=marsal&p=charles and https://gw.geneanet.org/dott?lang=en&n=marsal&p=francois+charles
  - Born **16 February 1811, Wingen, Bas-Rhin**; "Acte N°4", hour 21:00; witnesses Léonard WALTHER (cultivateur, 36) and Sébastien KOCHERT (cultivateur, 37); occupation laboureur/cultivateur.
  - Died **2 September 1887, Waterloo, Seneca County, New York** (kiefer; dott: "Usa, USA") — i.e. he emigrated and died in the family's New York village, not in Wingen. (The ott.fr Dentzel page cited in the dossier implied a Wingen death; that is superseded by these two trees and consistent with the son Christian Marshall's 1899 Waterloo death and burial.)
  - **Parents: Louis MARSAL (1769–1848) and Marie Madeleine (Madelaine) KOCHERT (1773–1846).**
  - Grandparents: **Jean MARSAL (c.1730–1772) & Marie Françoise EYBAND (1740–1773)**; **François Charles KOCHERT (1726–1818/19) & Marie Madeleine (Madelaine) KOEHLER (1728–1807/19)**.
  - Married **22 September 1834, Wingen** (Acte N°9, 18:00; witnesses Jean MARSAL, brother of the groom, tonnelier, 25; André HEICHELBECH, brother-in-law of the bride; George FREY, cousin of the bride; Léonard WALTER, maréchal-ferrant, 33) to **Françoise SCHANTZ** (b. 1810).
  - Children (kiefer/dott): Charles 1835; Françoise 1836; Anne Marie 1838/39; **Chrétien/Christian MARSAL 1841–1899**; Frédéric 1843–1846; Catherine 1846; Marguerithe 1849.
- **Françoise SCHANTZ** — https://gw.geneanet.org/dott?lang=en&n=schantz&p=francoise
  - Born **28 January 1810, Wingen**; parents **Jean-Georges Frédéric SCHANTZ (1771–1834)** and **Marguerite DENTZEL (1780–1853)**.
  - Paternal grandparents (children of Léonard): **Léonard SCHANTZ (d. before 1803) & Marguerite BREUNER**.
  - Maternal grandparents: **Christian DENTZEL (b. 1748) & Françoise Éléonore HELBLING (1749–before 1816)**, married 1775.
- **Evidence grade:** **derivative trees (MEDIUM at best)**. They give act numbers and witness names (as if read from the registers), but the register images were not viewed. Two things attempted:
  1. The `archives67.alsace.eu` ark link on dott's page (for François Charles Marsal's birth) was opened: it resolves to **Kriegsheim, "An X – Mariages 1793-1869", image 1 of 4** — i.e. not the Wingen act. Screenshot: `evidence_browse/archives67_wingen_1986932.png`. So the citation on Geneanet does not currently point to the right register.
  2. The Bas-Rhin viewer is a JavaScript "Adeloch" application; Wingen état civil (naissances 1811 acte 4; mariages 1834 acte 9; naissances 1841) was not located within this session's time box.
- **What the user could do:** at `archives67.alsace.eu` (Établissements/Archives d'Alsace, état civil) browse Wingen naissances 1811 (acte 4), mariages 1834 (acte 9), naissances 1841 and décès 1887 to verify and capture the acts; this would move the Marsal/Kochert/Schantz/Dentzel extension from derivative to record-verified.

---

## 4. Items attempted and not advanced

- **Joseph Metay (1760–1809) & Marie Charlotte Lafeuillade; John Robineau/Robino & Felicite Lacoste ("Languedoc"):** Geneanet public searches (Metay/Indiana; Lafeuillade/Indiana) returned only unrelated French families; no Fichier Origine relevance (19th-century Vincennes). Still open.
- **Catherine Mackin's parents / Irish county:** Geneanet search (Mackin/Catherine/New York) returned only unrelated indexed records (Paris 1801, Brooklyn 1899, Scotland marriages, Newry). Nothing adopted.
- **Quebec parish register images:** FamilySearch image ark redirects to sign-in; BAnQ/Drouin not opened. Fichier Origine transcriptions are the best available verification for now.
- **Pfalz (Hornbach/Neuhornbach) church books:** not searched (no free authenticated route); see the Boyer report §2.

---

## 5. Files written (all new)

```
research/deep-ancestry/browse_dec25.md
research/deep-ancestry/browse_dec25_findings.json
research/deep-ancestry/evidence_browse/fichier_origine_extracts.txt
research/deep-ancestry/evidence_browse/fichier_origine_16005_etienne_boyer.png
research/deep-ancestry/evidence_browse/geneanet_kiefer_marsal.png
research/deep-ancestry/evidence_browse/geneanet_dott_marsal.png
research/deep-ancestry/evidence_browse/archives67_wingen_1986932.png
```
