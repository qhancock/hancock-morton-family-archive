const { chromium } = require('playwright');
(async () => {
  const root = 'C:/Users/Quinn/HancockFamilyHistory';
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = [], failed = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', e => errors.push('PAGEERROR: ' + e.message));
  page.on('requestfailed', r => failed.push(r.url() + ' :: ' + (r.failure()?.errorText || '')));
  const failures = [];
  let total = 0;
  const check = (cond, msg) => { total++; if (!cond) failures.push(msg); console.log((cond ? 'PASS ' : 'FAIL ') + msg); };
  await page.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await page.waitForTimeout(1800);

  // stats on tree page (25 Dec Fredi / Alfredo integration)
  const treeText = await page.locator('body').innerText();
  check(/PEOPLE\s+286/i.test(treeText), 'tree stats show 286 people');
  check(/SOURCES\s+327/i.test(treeText), 'tree stats show 327 sources');
  check(/PLACES\s+35/i.test(treeText), 'tree stats show 35 places');
  check(/GENERATIONS\s+14/i.test(treeText), 'tree stats show 14 generations');
  await page.screenshot({ path: root + '/site/screenshots/final-tree.png' });

  // Carl's drawer via deep link
  await page.goto('file:///' + root + '/site/index.html#person=I004', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  let t = await page.locator('body').innerText();
  check(/Dr\. David G\. Morton/.test(t) && /Goldie Jakubowitz Morton/.test(t), 'Carl drawer names parents David and Goldie');
  check(/Marian/.test(t) && /Hannah/.test(t), 'Carl drawer names sisters Marian and Hannah');
  check(/Goldstein/.test(t), 'Carl drawer mentions Goldstein surname');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer.png' });
  const famTab = page.getByRole('button', { name: /^Family/ }).first();
  if (await famTab.count()) {
    await famTab.click(); await page.waitForTimeout(700);
    t = await page.locator('body').innerText();
    check(/Marian Morton/.test(t) && /Hannah Morton/.test(t), 'Carl Family tab lists Marian and Hannah');
    await page.screenshot({ path: root + '/site/screenshots/final-drawer-family.png' });
  }

  // John A. Hancock drawer (follow-up)
  await page.goto('file:///' + root + '/site/index.html#person=H_John', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Thomas Tyley Hancock/.test(t) && /Maria Catherine Salsman/.test(t), 'John A. Hancock drawer names probable Nova Scotia parents');
  check(/Boston/.test(t) && /Nova Scotia/.test(t), 'John drawer keeps Boston vs Nova Scotia birthplace conflict visible');
  check(/MURDERED|murdered/.test(t) && /Forestvale|Forest Vale|Forest Vale/i.test(t), 'John drawer records murder and Forestvale burial');

  // Clara Ahnfeldt drawer (follow-up)
  await page.goto('file:///' + root + '/site/index.html#person=H_Clarabell', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /probable/i.test(t), 'Clara drawer keeps Riseberga birth labelled probable');
  check(/Carl Ahnfeldt/.test(t) && /Anna Anderson/.test(t) && /Lindquist/.test(t), 'Clara drawer gives Carl Ahnfeldt and Anna Anderson and corrects Lindquist');
  check(/Steinbock/.test(t) && /Bellingham/.test(t), 'Clara drawer records Steinbock marriages and Bellingham remarriage');

  // David Morton drawer (follow-up)
  await page.goto('file:///' + root + '/site/index.html#person=M_David', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/S\.S\. Finland/.test(t) && /Mordka/.test(t), 'David drawer records 1921 S.S. Finland arrival as Mordka');
  check(/Morton David Goldstein/.test(t) && /Windsor/.test(t), 'David drawer records 1926 naturalization name and 1932 Windsor marriage');
  check(/first cousins/i.test(t) && /probable|probably/i.test(t), 'David drawer labels first-cousin link probable');

  // Hannah Goldstein drawer (probable sibling)
  await page.goto('file:///' + root + '/site/index.html#person=M_HannahG', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Mordechai David/.test(t) && /Abraham/.test(t) && /probable|probably/i.test(t), 'Hannah drawer names Mordechai David and probable brother Abraham');
  await page.goto('file:///' + root + '/site/index.html#person=M_Dora', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Yisrael Baruch/.test(t) && /unlinked/.test(t), 'Dora drawer names Yisrael Baruch and keeps Holocaust candidates unlinked only');

  // Lipscombe drawers
  await page.goto('file:///' + root + '/site/index.html#person=H_Charles', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Bromes Lipscombe/.test(t) && /Frederick George Lipscomb/.test(t) && /Mary Ann Wild Law/.test(t), 'Charles Lipscombe drawer names parents');
  check(/Bromer/.test(t) && /1953/.test(t), 'Charles Lipscombe drawer records 1953 death and Bromer/Bromes variant');
  await page.goto('file:///' + root + '/site/index.html#person=H_Sarah', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/William Burgess/.test(t) && /Edith Short/.test(t) && /William Dawe/.test(t), 'Sarah Burgess drawer keeps William Henry vs William Dawe conflict');
  await page.goto('file:///' + root + '/site/index.html#person=H_Winifred', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Leo Fix/.test(t) && /Charles Lipscombe/.test(t) && /Sarah Anne Lipscombe/.test(t), 'Winifred drawer records Leo Fix marriage with parents as witnesses');

  // ---- Justus / Friedenthal / Goitein drawers (25 Dec integration) ----
  await page.goto('file:///' + root + '/site/index.html#person=J_George', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/entry no\. 94/.test(t) && /14 August 1913/.test(t), 'George drawer records 1913 Hőgyész birth entry no. 94');
  check(/bérkocsis|cabman/.test(t) && /Friedenthal Friderika/.test(t), 'George drawer names parents Lajos (cabman) and Friderika');
  check(/2827 30th Ave W/.test(t) && /frozen[- ]foods/i.test(t), 'George drawer records 1950 census address and frozen-foods business');
  check(/Justus Solid Cedar Homes/.test(t) && /28 February 1946/.test(t) && /Satu Mare/.test(t) && /ten years early/.test(t), 'George drawer records 1995 obituary titles and corrected 28 February 1946 Satu Mare marriage');
  check(/György Justus/.test(t) && /9 February 1913/.test(t), 'George drawer separates the same-name cousin György Justus');
  check(/entry no\. 94/.test(t) && /not the same man/.test(t), 'George drawer keeps entry 94 and cousin warning');
  check(/DE_1995025934/.test(t) && /cremated/i.test(t) && /Bonney-Watson/.test(t), 'George drawer records WA death certificate and 1 September 1995 cremation');
  check(/15 February 1954/.test(t) && /7165452/.test(t), 'George drawer records 1954 Seattle naturalization index');
  check(/18 June 1948/.test(t) && /Geneva/.test(t) && /5 November 1953/.test(t), 'George drawer records 18 June 1948 Geneva arrival and 5 November 1953 petition');
  check(/1895/.test(t) && /separate record/.test(t) && /6 March 1948/.test(t) && /tension/i.test(t), 'George drawer excludes the 1895 Georges and keeps the Peter-birth chronology tension');
  const gFam = page.getByRole('button', { name: /^Family/ }).first();
  if (await gFam.count()) {
    await gFam.click(); await page.waitForTimeout(700);
    t = await page.locator('body').innerText();
    check(/Ferenc Justus/.test(t) && /József Justus/.test(t) && /János/.test(t), 'George Family tab lists siblings Ferenc, József and János');
    check(/Lajos Justus/.test(t) && /Friderica Friedenthal/.test(t), 'George Family tab lists parents Lajos and Friderica');
    await page.screenshot({ path: root + '/site/screenshots/final-drawer-george-family.png' });
  }

  await page.goto('file:///' + root + '/site/index.html#person=J_Lajos', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/20 September 1889/.test(t) && /12 September 1889/.test(t), 'Lajos drawer keeps 20 vs 12 September 1889 date conflict');
  check(/Móricz/.test(t) && /Nina Guthmann/.test(t), 'Lajos drawer names parents Móricz and Nina Guthmann');
  check(/bérkocsis|cabman/.test(t) && /Harc/.test(t) && /Auschwitz/.test(t), 'Lajos drawer records cabman occupation, Harc and Auschwitz');
  check(/June 1944/.test(t) && /Av\. G\. Saville Dodd 642/.test(t) && /4 October 1989/.test(t) && /Harc village chronicle/.test(t) && /Jakob Justitz/.test(t), 'Lajos drawer carries June 1944, 1989 PoT address, Harc chronicle and OFB grandparents');

  await page.goto('file:///' + root + '/site/index.html#person=J_Friderica', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/3 May 1889/.test(t) && /1 May/.test(t), 'Friderica drawer keeps 3 vs 1 May 1889 date conflict');
  check(/Rafael Friedenthal/.test(t) && /Verona Goitein/.test(t), 'Friderica drawer names parents Rafael Friedenthal and Verona Goitein');
  check(/Mucsi/.test(t) && /Auschwitz/.test(t), 'Friderica drawer records Mucsi and Auschwitz');

  await page.goto('file:///' + root + '/site/index.html#person=J_Rafael', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/15 November 1913/.test(t) && /Kecskemét/.test(t), 'Rafael drawer records 1913 Kecskemét death');
  check(/Saul Friedenthal/.test(t) && /Róza Mandel/.test(t) && /Verona Goitein/.test(t), 'Rafael drawer names parents Saul Friedenthal and Róza Mandel and wife Verona');
  check(/Helena Meisel/.test(t) && /conflict/i.test(t), 'Rafael drawer keeps the OFB Helena Meisel vs Róza Mandel conflict');
  check(/retired merchant/i.test(t) && /1913/.test(t), 'Rafael drawer records retired-merchant occupation');
  check(/Ermanno/.test(t) && /Gabor Bano/.test(t) && /CDEC/.test(t), 'Rafael drawer records CDEC children Ermanno and Gabor Bano');

  await page.goto('file:///' + root + '/site/index.html#person=J_Verona', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Hermann/.test(t) && /Sarolta Teller/.test(t), 'Verona drawer names parents Hermann Goitein and Sarolta Teller');
  check(/Adolf Rubin/.test(t) && /Rafael Friedenthal/.test(t), 'Verona drawer records both husbands Adolf Rubin and Rafael Friedenthal');
  check(/Adolfine/.test(t) && /Friderika/.test(t), 'Verona drawer names children Adolfine and Friderika');
  check(/11\/978/.test(t) && /5 February 1846/.test(t), 'Verona drawer records 5 February 1846 birth and burial plot 11/978');

  await page.goto('file:///' + root + '/site/index.html#person=J_HermannGoitein', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/rabbi of Hőgyész/i.test(t) && /Baruch Bendit Goitein/.test(t), 'Hermann Goitein drawer records Hőgyész rabbinate and father Baruch Bendit');
  check(/1805/.test(t) && /1859 or 1860/.test(t) && /conflict/i.test(t), 'Hermann Goitein drawer keeps 1805–1859/60 dates and conflict');
  check(/Verona/.test(t) && /probable/i.test(t), 'Hermann Goitein drawer labels Verona link probable');

  await page.goto('file:///' + root + '/site/index.html#person=J_Moricz', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/13 January 1858/.test(t) && /24 March 1929/.test(t), 'Móricz drawer records OFB dates 1858–1929');
  check(/eleven children/.test(t) && /Nina Guthmann/.test(t), 'Móricz drawer records eleven children and wife Nina Guthmann');
  check(/Regina/.test(t) && /unexplained/i.test(t), 'Móricz drawer keeps “Regina” conflict visible');
  check(/Jakob Justitz/.test(t) && /Rosi Bien/.test(t) && /Kalaser Gasse 114/.test(t), 'Móricz drawer carries OFB parents Jakob Justitz & Rosi Bien and Kalaser Gasse 114');
  check(/12 December 1882/.test(t), 'Móricz drawer records 12 December 1882 Hőgyész marriage');

  await page.goto('file:///' + root + '/site/index.html#person=J_Ferenc', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/19 March 1915/.test(t) && /Etelka Billitzer/.test(t) && /17 December 1940/.test(t), 'Ferenc drawer records 1915 birth and 1940 Budapest marriage');
  check(/DEGOB/.test(t) && /missing/i.test(t) && /survived/i.test(t), 'Ferenc drawer keeps labour-battalion “missing” vs DEGOB “survived” conflict');
  check(/96\/1950/.test(t) && /divorce/i.test(t) && /Jusztus János/.test(t), 'Ferenc drawer records 1940 entry court annotation (probably divorce) and János witness signature');

  await page.goto('file:///' + root + '/site/index.html#person=J_Jozsef', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/10 February 1918/.test(t) && /pécsváradi országút 54/.test(t), 'József drawer records 1918 Pécs birth entry and address');
  check(/Haifa/.test(t) && /13 November 1938/.test(t) && /Sde Yehoshua/.test(t) && /28 July 1976/.test(t) && /Gravez/.test(t), 'József drawer records 1938 Budapest marriage, 1976 Haifa death and Sde Yehoshua burial');

  await page.goto('file:///' + root + '/site/index.html#person=J_Janos', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/1 March 1920/.test(t) && /Pécs/.test(t) && /Brazil/.test(t), 'János drawer records 1920 Pécs birth and Brazil');
  check(/Roberto/.test(t) && /probable/i.test(t) && /probable-strong/.test(t), 'János drawer names Roberto Justus link as probable-strong, still not proved');
  check(/1946 Budapest survivor register/.test(t) && /10 June 2013/.test(t) && /Butantã/.test(t), 'János drawer records 1946 survivor register and 2013 São Paulo death/Butantã burial');

  await page.goto('file:///' + root + '/site/index.html#person=J_Lidia', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/17 May 1920/.test(t) && /Eger/.test(t) && /27 May 2005/.test(t), 'Lídia drawer records 1920 Eger birth and 2005 São Paulo death');
  check(/Gyula Weisz/.test(t) && /Iren Stern/.test(t), 'Lídia drawer records Yad Vashem Pages of Testimony for Gyula Weisz and Iren Stern');

  await page.goto('file:///' + root + '/site/index.html#person=J_Roberto', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/30 April 1955/.test(t) && /São Paulo/.test(t), 'Roberto Justus drawer records 1955 São Paulo birth');
  check(/probable/i.test(t) && /nephew/.test(t), 'Roberto Justus drawer labels probable nephew link and keeps caveat');

  await page.goto('file:///' + root + '/site/index.html#person=J_Blanka', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/29 September 1885/.test(t) && /15 August 1944/.test(t) && /Nagykónyi/.test(t), 'Blanka drawer records 1885 birth, Nagykónyi and 1944 Auschwitz');
  check(/Yad Vashem|Yad Vashem record/i.test(t) && /Gutmann/.test(t), 'Blanka drawer cites Yad Vashem record naming parents');

  await page.goto('file:///' + root + '/site/index.html#person=J_Paula', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Dombóvár/.test(t) && /Simon Fürst/.test(t) && /Guttmann/.test(t), 'Paula drawer records Dombóvár, Simon Fürst and parents Guttmann');

  await page.goto('file:///' + root + '/site/index.html#person=J_Miksa', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/textile merchant/i.test(t) && /Beila/.test(t) && /Béla/.test(t), 'Miksa drawer records textile merchant, Beila and Béla conflict');
  check(/conflict/i.test(t), 'Miksa drawer keeps the Miksa/Béla parent-name conflict');

  await page.goto('file:///' + root + '/site/index.html#person=J_GyorgyMiksa', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/31 March 1945/.test(t) && /Mauthausen/.test(t) && /Béla/.test(t), 'György Jusztusz (1929–1945) drawer records Mauthausen and Béla conflict');

  await page.goto('file:///' + root + '/site/index.html#person=J_Salamon', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/not merged/.test(t) && /Sándor/.test(t) && /Guttmann Linka/.test(t) && /unproven relative/i.test(t), 'Salamon drawer keeps Sándor Jusztusz unmerged, unproven relative (mother Guttmann Linka)');

  await page.goto('file:///' + root + '/site/index.html#person=J_Imre', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Boldyrevka/.test(t) && /not merged/.test(t), 'Imre drawer distinguishes Lajos’s brother (b. 1902) from nephew Imre (b. 1910)');

  // ---- Fredi / Alfredo, Eivor, Klara, Emeric, Gabriella and Madeleine drawers (25 Dec Fredi integration) ----
  await page.goto('file:///' + root + '/site/index.html#person=J_Fredi', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  t = await page.locator('body').innerText();
  check(/Fredi \(Alfredo\) Schönberger/.test(t), 'Fredi drawer shows full name Fredi (Alfredo) Schönberger');
  check(/31 March 1920/.test(t) && /Oradea/.test(t), 'Fredi drawer records 31 March 1920 Oradea birth');
  check(/Eugen Schonberger/.test(t) && /Hanna Berger/.test(t), 'Fredi drawer names parents via APESP forms Eugen Schonberger and Hanna Berger');
  check(/Eivor/.test(t) && /1953/.test(t) && /Belém/.test(t), 'Fredi drawer records Eivor and 1953 Belém marriage');
  check(/Three children, born 1956–1959, living; details withheld/.test(t), 'Fredi drawer withholds living children details');
  check(/2062279/.test(t) && /Eugene, Johanna/.test(t) && /1961/.test(t), 'Fredi drawer carries Madeleine 1961 Brazil records');
  check(/Chevra Kadisha/.test(t) && /not proved|probable/i.test(t), 'Fredi drawer keeps probable-not-proved and Chevra Kadisha caveats');
  check(/Sociedade Numismática/.test(t) && /2002/.test(t) && /2004/.test(t), 'Fredi drawer records probable SNB numismatic authorship');
  check(/Camexim/.test(t) && /63\.883\.748\/0001-08/.test(t) && /inapta/i.test(t) && /not a death record/i.test(t), 'Fredi drawer records Belém Camexim CNPJ and inapta-is-not-death caveat');
  check(/no marriage record has been seen|marriage record has not been seen|No Belém marriage record/i.test(t), 'Fredi drawer notes Belém marriage record remains unseen');
  check(/12 July 2013/.test(t) && /1004177-15\.2017\.8\.26\.0286/.test(t) && /Itu/.test(t), 'Fredi drawer records 12 July 2013 death from TJSP Itu alvará sentence');
  check(/Charles Tellier/.test(t) && /25 July 1953/.test(t) && /Stockholm/.test(t) && /ICEM/.test(t), 'Fredi drawer records ICEM 1953 voyage and Stockholm residence');
  check(/Largo do Paissandu/.test(t) && /Artesanato Merk/.test(t) && /brasileiro/.test(t) && /naturalisation/i.test(t), 'Fredi drawer records Largo do Paissandu, Artesanato Merk and naturalisation lead');
  check(/Nalle Nil/.test(t) && /Atibaia/.test(t) && /Espolio|Espólio/i.test(t), 'Fredi drawer records Nalle Nil, Atibaia house and 2022 Espólio');
  check(/0077274-20\.2012\.8\.26\.0002/.test(t) && /Rosina/.test(t) && /Irati/.test(t), 'Fredi drawer records namesake exclusions (São Paulo 2012 inventory, Irati)');
  check(!/alive in the 2000s/i.test(t) && !/death and burial not found/i.test(t) && !/Natália/.test(t), 'Fredi drawer drops stale death/Natália phrases');
  check(/BH-F-00032-01509-00062/.test(t) && /not digitised/i.test(t) && /not proved/i.test(t), 'Fredi drawer notes 1920 birth register not digitised and keeps identity probable');
  check(/Sámuel Schönberger/.test(t) && /Johanna Bleier/.test(t) && /Hani/.test(t), 'Fredi drawer carries probable grandparents Sámuel/Johanna and Hani/Janka');
  check(!/Krister|Curt Olov|Curt Olof|Suzanne Margareta|1957-10-29/.test(t), 'Fredi drawer does not publish living children names or dates');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer-fredi.png' });
  const fFam = page.getByRole('button', { name: /^Family/ }).first();
  if (await fFam.count()) {
    await fFam.click(); await page.waitForTimeout(700);
    t = await page.locator('body').innerText();
    check(/Eivor Theresia Margareta Schönberger/.test(t) && /Klara Koller/.test(t) && /Emeric Schönberger/.test(t) && !/Magdolna Schönberger/.test(t), 'Fredi Family tab lists Eivor, Klara, Emeric and no separate Magdolna');
    check(/Jenő \(Eugen\) Schonberger/.test(t) && /Janka \(Hani \/ Johanna\) Schonberger/.test(t), 'Fredi Family tab lists parents Jenő and Janka (Hani/Johanna)');
  }

  await page.goto('file:///' + root + '/site/index.html#person=J_Eivor', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Eivor Theresia Margareta Schönberger/.test(t), 'Eivor drawer shows her name');
  check(/29 October 1929/.test(t) && /Stockholm/.test(t) && /20 March 2001/.test(t) && /Belém/.test(t), 'Eivor drawer records 1929 Stockholm birth and 2001 Belém death');
  check(/Rudolf Wilhelm Nilsson/.test(t) && /Sigrid Margareta Renström/.test(t), 'Eivor drawer names parents Rudolf Nilsson and Sigrid Margareta Renström');
  check(/Three children, born 1956–1959, living; details withheld/.test(t) && /Segerstedt/.test(t), 'Eivor drawer withholds children and cites Segerstedt');
  check(/Camexim/.test(t) && /63\.883\.748\/0001-08/.test(t) && /26\/01\/1996/.test(t) && /not a death record/i.test(t), 'Eivor drawer records Belém Camexim partnership and inapta caveat');
  check(/ICEM/.test(t) && /Charles Tellier/.test(t) && /29 October 1929/.test(t) && /HK 1284/.test(t), 'Eivor drawer records ICEM roll and Swedish passport');
  check(/0017693-56\.2001\.8\.14\.0301/.test(t) && /Dina Claire/.test(t) && /Haddock Lobo 1310/.test(t) && /8 May 2012/.test(t) && /28 April 2014/.test(t), 'Eivor drawer records Belém inventory, apartment 91 and 2012/2014 dates');
  check(/Largo do Paissandu/.test(t) && /Artesanato Merk/.test(t) && /sueca/.test(t), 'Eivor drawer records Largo do Paissandu and Artesanato Merk');
  check(/Segerstedt only/i.test(t) && /20 March 2001/.test(t), 'Eivor drawer keeps 20 March 2001 Segerstedt-only caveat');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer-eivor.png' });

  await page.goto('file:///' + root + '/site/index.html#person=J_Klara', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Klara Koller/.test(t) && /born Schönberger/.test(t), 'Klara drawer names Klara Koller née Schönberger');
  check(/unproved|unproved/i.test(t) && /Ella/.test(t) && /no dates/i.test(t), 'Klara drawer keeps Yizkor Ella unproved and no dates');
  check(/Geni|MyHeritage/i.test(t) && /Living/.test(t), 'Klara drawer marks Geni-only lead and living/private status');

  await page.goto('file:///' + root + '/site/index.html#person=J_Emeric', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Emeric Schönberger/.test(t) && /deceased/i.test(t), 'Emeric drawer records deceased per Geni only');
  check(/Imre/.test(t) && /unproved/i.test(t) && /not linked|not merged/i.test(t), 'Emeric drawer keeps Yizkor Imre unproved/unlinked');

  await page.goto('file:///' + root + '/site/index.html#person=J_Jeno', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Jenő \(Eugen\) Schonberger/.test(t) && /18 May 1891/.test(t) && /Sámuel Schönberger/.test(t) && /Johanna Bleier/.test(t), 'Jenő drawer shows 18 May 1891, parents Sámuel Schönberger and Johanna Bleier');
  check(/29 March 1914/.test(t) && /entry 141/.test(t) && /Hani Berger/.test(t) && /4 April 1890/.test(t) && /kereskedősegéd/.test(t), 'Jenő drawer carries 1914 entry 141, Hani Berger b. 4 April 1890, shop assistant');
  check(/9 February 1945/.test(t) && /Wille/.test(t) && /17492892/.test(t) && /not a civil death record/i.test(t), 'Jenő drawer carries Yad Vashem 17492892 death at Wille 9 Feb 1945 as testimony');
  check(/Buchenwald/.test(t) && /52484/.test(t) && /17 June 1944/.test(t) && /air raid|Luftangriff/i.test(t) && /Buchenwald-Wille/.test(t), 'Jenő drawer records Buchenwald prisoner 52484, arrival 17 June 1944 and air-raid death');
  check(/Templomtér 13/.test(t) && /Szacsvay u\. 10/.test(t) && /Magdolna/.test(t) && /entry 931/.test(t), 'Jenő drawer carries Madeleine entry 931 (Templomtér 13) and Gabriella entry 385 (Szacsvay u. 10)');
  check(/one woman/.test(t) && /Hani, Jani, Janka and Johanna/.test(t), 'Jenő drawer states Hani/Jani/Janka/Johanna are one woman documented by entry 931');
  check(!/must not be confused with a different Jenő/.test(t) && !/has not been found/.test(t), 'Jenő drawer drops old other-Jenő and missing-birth-record statements');
  await page.goto('file:///' + root + '/site/index.html#person=J_Janka', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Janka \(Hani \/ Johanna\) Schonberger/.test(t) && /Hani/.test(t) && /Hanni/.test(t) && /Jani/.test(t) && /Johanna/.test(t), 'Janka drawer explains Hani/Hanni/Jani/Johanna/Janka name forms');
  check(/4 April 1890/.test(t) && /Salamon Berger/.test(t) && /Regina Leitmann/.test(t) && /Rómer u\. 5/.test(t), 'Janka drawer shows 4 April 1890, parents Salamon Berger and Regina Leitmann');
  check(/one woman under naming variants/i.test(t) && /entry 931/.test(t) && !/central open question/i.test(t), 'Janka drawer states naming variants are one woman, supported by Madeleine’s entry 931');

  await page.goto('file:///' + root + '/site/index.html#person=J_Gabriella', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/18 April 1918/.test(t) && /entry 385/.test(t) && /Szacsvay u\. 10/.test(t) && /Berger Jani\/Hani/.test(t) && /age 28/.test(t) && /age 27/.test(t), 'Gabriella drawer carries birth entry 385, Berger Jani/Hani, ages 28/27 and Szacsvay u. 10');
  check(/29 April 1945/.test(t) && /death act no\. 1132/.test(t) && /2 September 1946/.test(t) && /19 December 1946/.test(t), 'Gabriella drawer carries corrected civil-death annotation (act of 2 September 1946, entered 19 December 1946)');
  check(/Yad Vashem/.test(t) && /Ella/.test(t) && /11 January 1941/.test(t) && !/age 26/.test(t), 'Gabriella drawer identifies Ella (1941 marriage notice) and drops the old age 26');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer-gabriella-pass2.png' });

  await page.goto('file:///' + root + '/site/index.html#person=J_Madeleine', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/2 September 1916/.test(t) && /entry 931/.test(t) && /printed page 236/.test(t) && /Templomtér 13/.test(t), 'Madeleine drawer carries own birth entry 931: 2 September 1916, printed p. 236, Templomtér 13');
  check(/2 October 1916/.test(t) && /probably an error/i.test(t), 'Madeleine drawer keeps the family 2 October 1916 date labelled probably an error');
  check(/Ladislau/.test(t) && /Krausz/.test(t) && /7 May 1935/.test(t) && /9 January 1946/.test(t) && /1445/.test(t), 'Madeleine drawer carries Ladislau Krausz marriage 7 May 1935 and divorce 9 January 1946');
  check(/28 February 1946/.test(t) && /Satu Mare/.test(t) && /68-1946/.test(t) && /ten years early/.test(t), 'Madeleine drawer carries George marriage 28 February 1946 at Satu Mare; obituary 1936 ten years early');
  check(/entry 2025/.test(t) && /aged 73/.test(t) && /unrelated/i.test(t), 'Madeleine drawer explains the unrelated 1916 death entry 2025 (aged 73)');
  check(/2062279/.test(t) && /1961/.test(t) && /5349839/.test(t) && /Eugene, Johanna/.test(t) && /interpretation remains open/i.test(t), 'Madeleine drawer keeps 1961 São Paulo R.E. and Rio card, visit open');
  check(/entry 431/.test(t) === false && !/remains missing/i.test(t) && !/not directly proved/i.test(t), 'Madeleine drawer drops entry 431, missing-birth-record and unproved-parents statements');
  check(/31 January 1948/.test(t) && /5 November 1953/.test(t) && /15 February 1954/.test(t) && /naturalisation/i.test(t), 'Madeleine drawer adds 31 Jan 1948 arrival and 1953/54 naturalisation');
  check(/12611449/.test(t) && /deportation/i.test(t) && /not proof/i.test(t), 'Madeleine drawer adds YV 12611449 evidence note (not proof)');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer-madeleine-pass2.png' });

  await page.goto('file:///' + root + '/site/index.html#person=J_Peter', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Manhattan/.test(t) && /8621/.test(t) && /5493929/.test(t) && /side of 28|record 5493929/.test(t), 'Peter drawer records Manhattan birth index certificate 8621');
  check(/31 January 1948/.test(t) && /18 June 1948/.test(t) && /tension/i.test(t), 'Peter drawer keeps chronology tension between 31 Jan, 6 Mar and 18 Jun 1948');
  check(/Peter Gabor Justus/.test(t) && /naturalisation/i.test(t), 'Peter drawer records 1953 name variant Peter Gabor Justus');

  await page.goto('file:///' + root + '/site/index.html#person=J_Marta', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/31 January 1948/.test(t) && /NYT715_7540-0729/.test(t) && /Rome/.test(t), 'Marta drawer records 31 January 1948 Rome arrival index');
  check(/Washington Memorial Park/.test(t) && /SeaTac/.test(t) && /Wayside/.test(t) && /ovarian cancer/i.test(t), 'Marta drawer records full obituary, memorial and SeaTac burial');
  check(/Martha Eva Justus Krauss/.test(t) && /5 November 1953/.test(t), 'Marta drawer records 1953 petition name variant Martha Eva Justus Krauss');
  check(/Marta Justus Foldi/.test(t) && /10 June 2013/.test(t) === false, 'Marta drawer keeps her own identity');

  await page.goto('file:///' + root + '/site/index.html#person=J_Rafael', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Katalin Braun/.test(t) && /Braun Katalin/.test(t) && /Samuel Friedenthal/.test(t) && /Sophia Katz/.test(t), 'Rafael drawer adds Katalin Braun correction and Samuel/Sidney Friedenthal context');
  check(!/Natália/.test(t), 'Rafael drawer drops Natália');

  await page.goto('file:///' + root + '/site/index.html#person=J_Ignac', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  check(/Katalin Braun/.test(t) && /Braun Katalin/.test(t) && !/Natália/.test(t), 'Ignác drawer corrects mother to Katalin Braun');

  await page.goto('file:///' + root + '/site/index.html#person=J_Natalia', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  check(/Katalin Braun/.test(t) && /Braun Katalin/.test(t) && !/Natália/.test(t), 'Katalin Braun drawer shows corrected name and drops old reading');

  await page.goto('file:///' + root + '/site/index.html#person=J_GaborBano', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  check(/1942/.test(t) && /540 Park/.test(t) && /Alice Bano/.test(t) && /1887/.test(t) && /1888/.test(t), 'Gábor Bánó drawer adds 1942 draft card and 1887/1888 conflict');
  check(/Queen Elizabeth/.test(t) && /523991/.test(t) && /Alice/.test(t), 'Gábor Bánó drawer adds 1956 Queen Elizabeth return and Alice');

  await page.goto('file:///' + root + '/site/index.html#person=J_LadislauKrausz', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  check(/Vulcania/.test(t) && /11 February 1948|11 Feb 1948/.test(t) && /not merged/i.test(t), 'Krausz drawer records 1948 Vulcania homonym as unresolved/not merged');

  await page.goto('file:///' + root + '/site/index.html#person=J_Janos', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  check(/Florida/.test(t) && /Marseille/.test(t) && /3 April 1949/.test(t) && /23 December 1958/.test(t), 'János drawer adds 1949 S/S Florida and 1958-61 New York visits');

  await page.goto('file:///' + root + '/site/index.html#person=J_Roberto', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  check(/23 December 1958/.test(t) && /30 April 1955/.test(t) && /probable-strong/i.test(t), 'Roberto drawer adds 1958-61 New York visits and keeps probable-strong caveat');

  await page.goto('file:///' + root + '/site/index.html#person=J_Magdolna', { waitUntil: 'load' });
  await page.waitForTimeout(1400);
  t = await page.locator('body').innerText();
  const magOpen = await page.evaluate(() => !!document.querySelector('#personDrawer.is-open'));
  check(!magOpen && !/entry 431/.test(t), 'removed J_Magdolna deep link opens no separate-person drawer');

  await page.goto('file:///' + root + '/site/index.html#person=J_LadislauKrausz', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Ladislau \(László\) Krausz/.test(t) && /7 May 1935/.test(t) && /9 January 1946/.test(t) && /1445/.test(t), 'Krausz drawer records 7 May 1935 marriage and 9 January 1946 divorce from entry 931 annotation');
  check(/Romanian marginal annotation/i.test(t) && /254-1935/.test(t) && /entry 931/.test(t), 'Krausz drawer cites the Romanian marginal annotation on entry 931');
  check(/No dates, parents or occupation are stated|Not stated in any record read/i.test(t), 'Krausz drawer states no dates are known');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer-krausz.png' });

  await page.goto('file:///' + root + '/site/index.html#person=J_LajosFriedenthal', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Saul Friedenthal/.test(t) && /4× zoom/.test(t) && /Helena Meisel/.test(t) && /Róza Mandel/.test(t) && !/Lajos Friedenthal/.test(t), 'Saul Friedenthal drawer records correction from Lajos and Helena Meisel/Róza Mandel conflict');

  await page.goto('file:///' + root + '/site/index.html#person=J_JakobJustitz', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Jakob Justitz/.test(t) && /Hőgyész/.test(t) && /fisch/i.test(t) && /Hermann Justitz/.test(t) && /Hani Engel/.test(t) && /Rosi Bien/.test(t), 'Jakob Justitz drawer carries OFB parents, fish dealer occupation and wife Rosi Bien');

  await page.goto('file:///' + root + '/site/index.html#person=J_HermannJustus', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Hermann Justus/.test(t) && /Schneidermeister/i.test(t) && /Móricz/.test(t) && /20 May 1860/.test(t) && /27 May 1921/.test(t), 'Hermann Justus drawer records master tailor, brother of Móricz, 1860–1921');

  await page.goto('file:///' + root + '/site/index.html#person=J_HermannErmanno', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Ermanno \(Hermann\) Friedenthal/.test(t) && /CDEC/.test(t) && /Chief Rabbi of Kecskemét/i.test(t) && /Milan/.test(t) && /26 September 1970/.test(t), 'Ermanno Friedenthal drawer records CDEC rabbinate and 1970 death');

  await page.goto('file:///' + root + '/site/index.html#person=J_Janos', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Av\. G\. Saville Dodd 642/.test(t) && /4 October 1989/.test(t) && /1946 Budapest survivor register/.test(t), 'János drawer carries 1989 PoT São Paulo address and 1946 survivor register');
  await page.goto('file:///' + root + '/site/index.html#person=J_Samuel', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Sámuel Schönberger/.test(t) && /30 October 1916/.test(t) && /lead/i.test(t) && /not merged/i.test(t), 'Sámuel drawer keeps 30 Oct 1916 death index as unmerged lead');

  // ---- Pass B (browser re-pass: Hancock, Boyer, deep ancestry, Morton) drawers ----
  const passBCases = [
    ['H_Jack', [/Jack Wilfred Lipscombe/, /3 July 1914/, /8 February 2008/, /Austin Memorial Park/, /glider pilot/i, /Betty Jo Howard/, /fourth child/i], 'Jack Lipscombe drawer (fourth child, obituary, Austin burial)'],
    ['H_Winifred', [/26 December 1955/, /Leo Fix/, /Evergreen-Washelli/, /shared bronze marker/i, /7 September 1895/], 'Winifred Fix drawer (1955 death, shared marker)'],
    ['H_Sidney', [/ED 40-59/, /house 107/, /Contractor/, /no John Hancock child/i, /Jacqueline Ziegler/, /enumerator\/index inconsistency/i, /Archibald/], 'Sidney Hancock drawer (1950 census, no John, sex-field inconsistency, Archibald)'],
    ['H_Violet', [/ED 40-59/, /Bookkeeping/, /citizen/i, /no John/i, /Jack Wilfred/], 'Violet Hancock drawer (1950 census, citizen, brother Jack)'],
    ['H_Robert', [/Robert F\./, /Robert S\./, /unresolved/i, /1940 census/], 'Robert Hancock drawer (F/S conflict unresolved)'],
    ['H_Charles', [/Jack Wilfred Lipscombe/, /25172071/, /1869 1953/, /four children/i], 'Charles Lipscombe drawer (fourth child, headstone)'],
    ['H_Sarah', [/Jack Wilfred Lipscombe/, /25172102/, /four children/i], 'Sarah Lipscombe drawer (fourth child, headstone)'],
    ['I011', [/Christian Marshall/, /Catherine Mackin/, /headstone/, /Mrs\. Henry Nunnold/i, /SS-5/, /original SS-5.*not viewed|not viewed.*original SS-5/i, /26 June 1900/], 'Mary Catherine Marshall drawer (proof + caveat)'],
    ['I018', [/16 November 1899/, /Waterloo/, /256898357/, /1847/, /François Charles Marsal/, /Marie Madeleine Kochert/, /Marsal Chrétien/, /1894/], 'Christian Marshall drawer (death at Waterloo, headstone, Marsal parents, 1841 table, 1894 directory)'],
    ['I019', [/1847/, /1838/, /Mrs\. Henry Nunnold/, /Saint Mary/], 'Catherine Mackin drawer (1847/1838 conflict, obituary)'],
    ['I016', [/Neuhornbach/, /Anna Maria Nunnold/, /Johannes Nunold/, /Anna Maria Dietrich/, /probable \(B\+\)|B\+/, /Holy Sepulchre/, /original Hornbach.*not viewed/i], 'Henry Nunnold drawer (Hornbach parents, first cousins, Neuhornbach, Holy Sepulchre)'],
    ['I_PeterNunnold', [/Peter Nunnold/, /Neuhornbach/, /54th New York/i, /Louis Nunnold/], 'Peter Nunnold drawer (Neuhornbach baptism, Civil War)'],
    ['I_HaroldNunnold', [/Harold W\. Nunnold/, /4 November 1902/, /28 July 1982/, /probable/i, /masked/i, /New York/], 'Harold Nunnold drawer (probable son, masked parents, conflict)'],
    ['I006', [/Paul Joseph Boyer/, /2266 Scottwood/, /3927 Drexel/, /18 October 1971/, /not yet documented|not yet found/i], 'Paul Boyer drawer (full name, 1950/1971 addresses, occupation open)'],
    ['I012', [/15 September 1887/, /Mount Calvary/, /143rd Indiana/i, /143rd Ind Inf/, /28 January 1865/, /17 October 1865/, /namesakes/i, /probable/i], 'Charles Boyer drawer (1887 death, Civil War, Book Five, namesakes, probable parentage)'],
    ['I099', [/Arthur Tessier/, /Jeanne Mesme/, /Breil/, /Fichier Origine 243904/], 'Urbain Tessier drawer (Fichier Origine parents)'],
    ['I083', [/Marie Sajot/, /Marie Fageau/, /Allot Sajot/, /Jeanne Dubourg/], 'Marie Sajot drawer (correction from Fageau)'],
    ['I076', [/Pierre You/, /Renée Turcot/, /André You/, /Montréal/, /La Rochelle/], 'Pierre You drawer (parents, grandparents, Montréal death conflict)'],
    ['M_HannahG', [/Rose Prumnicki/, /Providence Hospital/, /3338 Calvert/, /15,336|15336/, /21 May 1940/, /probable \(strong\)/i, /not proved/i, /1901/, /Częstochowa/], 'Hannah Goldstein drawer (1940 certificate, Prumnicki, probable-strong sibling)'],
    ['M_RoseJak', [/Rose Prumnicki/, /Rose \?/, /Prumnicki/], 'Rose Prumnicki drawer (maiden name with caveat)'],
    ['M_MordechaiDavid', [/David Jacobs/, /Morris Jakubowitz/, /Mordechai David/, /Brame/, /M\. A\. Jacobs/], 'Mordechai David drawer (certificate forms, sibling leads)'],
    ['M_Israel', [/Rebecca Krasner/, /Workmen.s Circle/, /Clover Hill/, /Goldstein.s Bakery/i, /1879/, /1873/, /Sarah Malamud/], 'Israel Goldstein drawer (certificate, obituary, Rebecca, burial conflict)'],
    ['M_Abraham', [/21 August 1948/, /Machpelah/, /Rose \?/, /Mrs\. D\. Brame/, /M\. A\. Jacobs/, /22 August/], 'Abraham Jakubowitz drawer (1948 certificate, obituary, sibling leads)'],
  ];
  for (const [pid, res, label] of passBCases) {
    await page.goto('file:///' + root + '/site/index.html#person=' + pid, { waitUntil: 'load' });
    await page.waitForTimeout(1500);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), label);
  }

  // ---- C2 strategy pass (Hancock/Lipscombe, Boyer/Nunnold/Marsal, Morton/Goldstein) drawers ----
  const c2Cases = [
    ['H_Sidney', [/Sidney Archobold Hancock/, /Archobold/, /Archibald/, /9 September 1918/, /2624 Western/, /Clarabell Steinbock/, /514 Eighth Ave/, /Stepson/], 'Sidney Hancock drawer (Archobold draft card, 1900 Soundex, 1920 stepson)'],
    ['H_John', [/household 53/, /1871 census manuscript/i, /514 Eighth Ave/, /E\.?D\.?\s*25/, /probable \(B\+\)/i, /1859/, /1862/, /Paulsen/, /baptism/], 'John A. Hancock drawer (1871 manuscript parents, 1900 Soundex, caveats)'],
    ['H_Clarabell', [/25 June 1887/, /Barkåkra/, /Amerika/, /514 Eighth Ave/, /February 1876/, /Frances B\. Steinbock/, /Martha Rantz/, /Kutz/], 'Clara Ahnfeldt drawer (1887 departure, 1900 Soundex, Harry Steinbock conflict)'],
    ['H_HarrySteinbock', [/Harry Clark Steinbock/, /Woodbury, New Jersey/, /30 March 1881/, /10 March 1949/, /12 September 1917/, /1942/, /S\. A\. Hancock/, /107 NW 83rd/, /Frances B\. Steinbock/, /Martha Rantz/, /Kutz/, /Acacia/], 'Harry Clark Steinbock drawer (drafts, death certificate, later wife, mother-name conflict)'],
    ['H_Jack', [/Mount View School District 120/, /R\.F\.D\. 4/, /1921/, /1923/, /1926/, /July 3 1914/, /state index reads “Charles”|indexed “Charles”|written “Charles”/i], 'Jack Lipscombe drawer (Mount View school censuses 1921–1926, R.F.D. 4)'],
    ['H_FlorenceMaud', [/S\. E\. Bacon/, /17 February 1917/, /Orchard, Kitsap/, /1308/], 'Florence Lipscombe Bacon drawer (1917 marriage certificate, spouse)'],
    ['H_Winifred', [/Leo Fix/, /25 July 1926/, /Charles Lipscombe/, /Sarah Anne Lipscombe/, /William C\. Bowman/, /97094/], 'Winifred Fix drawer (1926 certificate, witnesses, officiant)'],
    ['I016', [/8 August 1840/, /Hornbach/, /Johannes Nunold/, /Anna Maria Dietrich/, /Heinrich Nunold/, /Barbara Koch/, /Johannes Balthasar Nunold/, /Johann Dietrich/, /Magdalena Meyer/, /first cousins/i], 'Henry Nunnold drawer (Hornbach parents, ancestors, first cousins)'],
    ['I026', [/Anna Maria Dietrich/, /30 March 1813/, /Hanviller/, /Johannes Nunold/, /10 March 1840/, /not the mother/i, /Anna Maria Bickel/], 'Anna Maria Dietrich drawer (identity, parents, marriage, not the 1799 children’s mother)'],
    ['I_NunoldJohannes', [/Johannes Nunold/, /Schreiner/, /1812/, /Heinrich Nunold/, /Barbara Koch/, /10 March 1840/, /Anna Maria Dietrich/], 'Johannes Nunold drawer'],
    ['I_NunoldHeinrich1771', [/Heinrich Nunold/, /10 June 1771/, /23 March 1846/, /Zimmermann/, /Kalkbrenner/, /Anna Maria Strempel/, /Barbara Koch/], 'Heinrich Nunold 1771 drawer'],
    ['I_NunoldJohannHeinrich1799', [/Johann Heinrich Nunold/, /23 October 1799/, /Leinenweber/, /Anna Maria Bickel/, /16 August 1824/, /Catherine Nunnold Kolb/, /first cousins/i], 'Johann Heinrich Nunold 1799 drawer'],
    ['I_NunoldAnnaMariaBickel', [/Anna Maria Bickel/, /30 May 1802/, /Hornbach/, /Kleinsteinhausen/, /Johann Georg Bickel/, /Anna Barbara Homberg/], 'Anna Maria Bickel drawer'],
    ['I_NunnoldHeinrich1829', [/Heinrich Nunold/, /18 October 1829/, /first cousin/i, /WikiTree Nunnold-9/, /Rochester/], 'Heinrich Nunold 1829 drawer'],
    ['I027', [/acte no\. 4/, /2126594/, /acte no\. 9/, /2126816/, /Louis Marsal/, /Madeleine/, /Françoise Schantz/, /Jean George Schantz/, /Marguerithe Dentzel/, /2 September 1887/], 'François Charles Marsal drawer (original Wingen acts documented, 1887 derivative)'],
    ['I028', [/28 January 1810/, /Jean George Schantz/, /Marguerithe Dentzel/, /22 September 1834/, /2126816/, /Geneanet/], 'Françoise Schantz drawer'],
    ['I_MarsalLouis', [/cultivateur/, /aubergiste/, /42/, /63/, /Louis Marsal/, /1769/, /derivative/i], 'Louis Marsal drawer'],
    ['I_MarsalMarieMadeleineKochert', [/Madelaine/, /Kochert/, /1811/, /1834/, /1773/, /derivative/i], 'Madeleine Kochert drawer'],
    ['I032', [/Jean-Georges Frédéric Schantz/, /Jean George Schantz/, /laboureur/, /1834/, /Geneanet/], 'Jean-Georges Frédéric Schantz drawer (act form Jean George Schantz)'],
    ['I033', [/Marguerite Dentzel/, /Marguerithe Dentzel/, /1834/, /not quoted/i, /Geneanet/], 'Marguerite Dentzel drawer'],
    ['I018', [/Marsal Chrétien/, /9 June 1841/, /Wingen/, /François Charles Marsal/, /Françoise Schantz/, /1894/, /Nunnold Bros|NUNNOLD BROTHERS/i, /Edwin P\. Mackin/], 'Christian Marshall drawer (1841 table, 1894 Seneca directory)'],
    ['I006', [/3927 Drexel/, /1950/, /2266 Scottwood/, /Paul Joseph Boyer/], 'Paul J. Boyer drawer (1950 Drexel address)'],
    ['I012', [/15 September 1887/, /Mount Calvary/, /143rd Indiana/i, /143rd Ind Inf/, /28 January 1865/, /17 October 1865/, /namesakes/i, /probable/i], 'Charles Boyer drawer (1887 death, Civil War, Book Five, namesakes, probable parentage)'],
    ['I034', [/native of Montreal in Canada aged about 59y/i, /8 Aug 1786/, /Tere Haute|Terre Haute/i, /Old Cathedral/], 'Louis-Hector Boyer drawer (Old Cathedral burial transcription)'],
    ['I031', [/Laderounte/, /17 Dec 1808/, /Old Cathedral/, /Seguin/], 'Barbe Catherine Seguin drawer (Laderounte burial transcription)'],
    ['M_Goldie', [/11 June 1971/, /16215 Oxley/, /Fort Ord/, /Marian\) Shapiro of Cleveland/i, /Hannah/, /three brothers, two sisters and two grandchildren/], 'Goldie Morton drawer (1971 obituary found, Fort Ord, Marian Shapiro)'],
    ['M_David', [/Fort Ord/, /June 1971/, /11 June 1971/, /Marian\) Shapiro of Cleveland/i], 'David Morton drawer (Carl at Fort Ord June 1971)'],
    ['M_Marian', [/Marian Morton Shapiro/, /Shapiro/, /Cleveland, Ohio/, /Zion Memorial Park/, /274319863/, /Beloved Wife & Mother/, /1939/, /1978/, /compiled/i], 'Marian Morton Shapiro drawer (Cleveland, Zion Memorial Park, compiled dates)'],
    ['M_Rose', [/364607642/, /Rose Sarah Goldstein/, /Hannah Jakubowicz/, /23 January 1912/, /23 February 1912/, /Czenetochowa|Częstochowa/i, /Israel Goldstein/], 'Rose S. Jacobs drawer (NUMIDENT SS-5, date conflict)'],
    ['M_HannahG', [/Hannah Jakubowicz/i, /364607642/, /Rose Sarah Goldstein/, /probable \(strong\)/i, /not proved/i, /10230 Dexter/, /Townsend 8-4929/i], 'Hannah Goldstein drawer (SS-5 corroboration, bakery, sibling still probable strong)'],
    ['M_Israel', [/10230 Dexter/, /Townsend 8-4929/i, /first anniversary/i, /December 1936/, /364607642/, /Hannah Jakubowicz/], 'Israel Goldstein drawer (Goldstein’s Bakery 10230 Dexter, first anniversary 1936)'],
    ['M_Abraham', [/9404 Oakland/, /Co-operative Bakery/i, /19 December 1936/, /30 years/i, /unveiling/i, /10 April 1949/, /Mendel Jakubowicz/], 'Abraham Jakubowitz drawer (Co-operative Bakery 1936, unveiling 1949, Mendel not linked)'],
    ['M_CarlG', [/24 April 1987/, /14 April 1987/, /Stephen/, /Gretchen Berk/, /Seymour Morton/, /Dr\. David Morton/, /Morris Morton/, /Rose\) Jacobs/], 'Carl Goldstein drawer (1987 obituary)'],
    ['M_Mollie', [/29 December 2002/, /3 January 2003/, /Eddy Gelberg/, /Maury Jacobs/, /Goldie Morton/, /Rose Mankoff/], 'Mollie Gelberg drawer (2003 obituary)'],
  ];
  for (const [pid, res, label] of c2Cases) {
    await page.goto('file:///' + root + '/site/index.html#person=' + pid, { waitUntil: 'load' });
    await page.waitForTimeout(2600);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), label + (res.every(rx => rx.test(t)) ? '' : ' MISSING=' + res.filter(rx => !rx.test(t)).map(String).join(',')));
  }

  // ---- New artifact viewers ----
  const artifactCases = [
    ['a_justus_1950_census', [/Justus, George R\./, /2827 30th Ave W/, /frozen foods/i, /Rengei, Hedwig/], '1950 Justus census household crop'],
    ['a_george_justus_obituary_1995', [/Justus Solid Cedar Homes/, /Feb\. 28, 1936/, /Federal Way/, /Hogyesz/], 'George R. Justus 1995 obituary clipping'],
    ['a_justus_birth_1913_entry94', [/Folyó szám \(entry no\.\): 94/, /György, fiú, izr\./, /bérkocsis/, /Friedenthal Friderika/], 'Hőgyész 1913 birth entry no. 94'],
    ['a_justus_marriage_1912_entry34', [/Folyó szám: 34/, /Jusztus Móricz/, /Guthmann Nina/, /Goitein Verona/, /Friedenthal Frida/], 'Hőgyész 1912 marriage entry no. 34'],
    ['a_jozsef_birth_1918_entry124', [/Folyó szám: 124/, /József, fiú, izr\./, /pécsváradi országút 54/, /27 February 1918/], 'Pécs 1918 birth entry no. 124'],
    ['a_rafael_friedenthal_death_1913', [/Folyó szám: 1028/, /Friedenthal Rafael/, /Friedenthal Saul/, /Mandel Róza/, /77 éves/, /Helena Meisel/], 'Kecskemét 1913 Rafael Friedenthal death entry (Saul corrected)'],
    ['a_rafael_friedenthal_death_1913_parents_zoom', [/Friedenthal Saul/, /Mandel Róza/, /not Lajos/, /4× zoom/], 'Kecskemét 1913 parents’ cell zoom (Saul / Róza)'],
    ['a_ferenc_etelka_marriage_1940', [/Folyószám: 1644/, /Billitzer Etelka/, /Friedenthal Frida/, /építési rajzoló/, /96\/1950/, /Jusztus János/], 'Budapest 1940 Ferenc–Etelka marriage entry with 1950s court note'],
    ['a_ferenc_etelka_marriage_1940_note', [/96\/1950/, /1950\. márc\. 7/, /1957\. máj\. 8/, /Török Sán/, /divorce/i, /Jusztus János/], 'Budapest 1940 entry 1644 court annotation zoom'],
    ['a_george_justus_death_certificate_1995', [/DE_1995025934/, /HOGYESZ/, /LOUIZ JUSZTUSZ/, /FREDERIKA FRIEDENTHAL/, /Madeleine J\. Justus/, /CREMATION/, /BONNEY-WATSON/], 'Washington 1995 George R. Justus death certificate'],
    ['a_george_justus_naturalization_index_1954', [/15 Feb 1954/, /7165452/, /Seattle/, /Image Unavailable/], 'FamilySearch 1954 naturalization index for George Justus'],
    ['a_jozsef_justus_gravez_haifa_1976', [/28 Jul 1976/, /Sde Yehoshua/, /Row 30/, /Spot 62/, /Hevra Kadisha Haifa/], 'Gravez / Hevra Kadisha Haifa burial record for József'],
    ['a_hogyesz_ofb_moricz_justus_nina_guthmann', [/Moritz JUSTUS/, /13 Jan 1858/, /Kalaser Gasse/, /Jakob JUSTITZ/, /Rosi BIEN/, /Nina GUTHMANN/, /Abraham GUTHMANN/, /Pepi WEIß/, /12 Dec 1882/], 'Online-OFB Hőgyész Móricz and Nina family reports'],
    ['a_benedek_goitein_death_1921', [/Folyó szám: 1202/, /Goitein Benedek/, /Teller Sarolta/, /órasműves/], 'Budapest 1921 Benedek Goitein death entry'],
    ['a_ancestry_rio_alfredo_search', [/results for Alfredo Schonberger/, /Alfred Schönberger/, /Elvira Schenberger/, /1–5 of 5/, /4949749/], 'Ancestry Rio card search results (blurred index)'],
    ['a_descopera_jeno_marriage_index', [/Oradea - căsătoriți/, /BH-F-00032-01509-00033/, /Schonberger Jeno/, /29 March 1914/, /candidate/i, /bride is not shown/i], 'Descoperă Oradea marriage index for Jenő'],
    ['a_descopera_gabriella_birth_index', [/Oradea - născuți/, /BH-F-00032-01509-00060/, /Schonberger Gabriella/, /18 April 1918/, /not been viewed/i], 'Descoperă Oradea birth index for Gabriella'],
    ['a_apesp_delegacia_alfred_madeleine', [/Alfred Schonberger/, /3273460/, /Eugen Schonberger/, /Hanna Berger/, /1809431/, /406252/, /Madeleine Joan Schonberger Justus/, /2062279/, /not a screenshot/i, /Emissão R\.E\./], 'APESP Delegacia index rendered rows (Alfred + Madeleine)'],
    ['a_segerstedt_alfredo_eivor', [/Alfredo Schönberger/, /1920-03-31/, /Eivor Theresia Margareta/, /2001-03-20/, /Vigda 1953/, /name and year withheld/, /redacted/i], 'Segerstedt genealogy capture (children redacted)'],
    ['a_camexim_cnpj_alfred_eivor', [/CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA/, /63\.883\.748\/0001-08/, /ALFRED SCHONBERGER/, /EIVOR TERESIA MARGARETA SCHONBERGER/, /20\/11\/1991/, /26\/01\/1996/, /INAPTA/, /06\/11\/2018/, /not a death record/i], 'Camexim CNPJ rendered table (Alfred + Eivor, Belém)'],
    ['a_schonberger_marriage_1914_entry141', [/entry \(Folyó szám\) 141/, /Schönberger Jenő/, /kereskedősegéd/, /1891\. május 18/, /Schönberger Sámuel/, /Bleier Johanna/, /Berger Hani/, /varrónő/, /1890/, /Berger Salamon/, /Leitmann Regina/, /Rómer u\. 5/], 'Oradea marriage entry 141 (Jenő × Hani, 1914)'],
    ['a_gabriella_birth_1918_entry385', [/entry \(Folyó szám\) 385/, /1918\. ápr\. 18/, /1918\. ápr\. 29/, /Gabriella/, /Schönberger Jenő/, /age 28/, /Berger Jani\/Hani/, /age 27/, /Szacsvay u\. 10/, /29 Aprilie 1945/, /Actul de moarte No\. 1132/, /2 Septemvrie 1946/, /19 Decemvrie 1946/], 'Oradea Gabriella birth entry 385 (1918) with corrected annotation'],
    ['a_gabriella_birth_1918_entry385_annotation', [/29 Aprilie 1945/, /1132/, /2 Septemvrie 1946/, /19 Decemvrie 1946/], 'Oradea Gabriella entry 385 death annotation'],
    ['a_madeleine_birth_1916_entry931', [/entry \(Folyó szám\) 931/, /printed page 236/i, /1916\. okt\. 3/, /1916\. szept\. 2/, /Magdolna/, /Schönberger Jenő/, /Berger Jani \[Hani\]/, /Templomtér 13/, /Madeleine’s own birth entry/, /entry 2025/], 'Oradea Madeleine own birth entry 931 (1916)'],
    ['a_madeleine_birth_1916_entry931_annotations', [/Ladislau Krausz/, /7 Maiu 1935/, /254-1935/, /1445/, /9 Ianuarie 1946/, /George Justus/, /Satu-Mare/, /28 Februarie 1946/, /68-1946/, /4 Martie 1946/], 'Oradea entry 931 marginal annotations (Krausz 1935/1946; Justus 1946 Satu Mare)'],
    ['a_death_1916_entry2025_unrelated', [/entry \(Folyó szám\) 2025/, /26 November 1916/, /73/, /Klein Magdolna/, /Mihály/, /tüdőgyulladás/, /unrelated/], 'Oradea 1916 death entry 2025 (unrelated 73-year-old)'],
    ['a_hancock_1950_census', [/ED 40-59/, /house 107/i, /Sidney Hancock/, /Contractor/, /Violet Hancock/, /Bookkeeping/, /Robert Hancock/, /Ernest Ziegler/, /Jacqueline Ziegler/, /No John Hancock child/i, /“M”/], '1950 Hancock census household crop'],
    ['a_lipscombe_charles_sarah_headstones', [/CHARLES B\. LIPSCOMBE/, /1869 1953/, /SARAH ANN LIPSCOMBE/, /1870 1945/, /Jack Wilfred Lipscombe/], 'Lipscombe Charles and Sarah headstones'],
    ['a_lipscombe_fix_winifred_leo_marker', [/LEO FIX/, /JULY 1, 1902/, /SEPT\. 16, 1988/, /WINIFRED G\. FIX/, /SEPT\. 7, 1895/, /DEC\. 26, 1955/], 'Winifred and Leo Fix shared marker'],
    ['a_marshall_mackin_headstone', [/CHRISTIAN MARSHALL/, /JUNE 9, 1841/, /NOV 16, 1899/, /CATHERINE MACKIN HIS WIFE/, /1847 – 1914/, /circa 1838/], 'Christian Marshall and Catherine Mackin headstone'],
    ['a_marshall_catherine_obituary_1914', [/Mrs\. Catherine Marshall/, /widow of Christian Marshall/, /Mrs\. Henry Nunnold, of Detroit/, /five sons/, /St\. Mary’s cemetery|St\. Mary's cemetery/i], 'Catherine Mackin Marshall 1914 obituary clipping'],
    ['a_charles_boyer_civil_war_headstone', [/CHARLES BOYER/, /CO\. C\./, /143RD IND\. INF\./, /15 Sep 1887/, /1975/i, /no dates on the stone/i], 'Charles Boyer Civil War headstone'],
    ['a_fichier_origine_etienne_boyer', [/BOYER \/ LAFONTAINE \/ LE BOUVIER/, /Étienne/, /Claude LE BOUVIER/, /Sébastienne RAVENEAU/, /Gilles RAVENEAU/, /Marguerite FRANÇOYS/, /16005/], 'Fichier Origine fiche 16005 for Étienne Boyer'],
    ['a_mi_death_1940_anna_goldstein', [/Anna Goldstein/, /Providence Hospital/, /3338 Calvert/, /Rose Prumnicki/, /265265/, /5717/, /David S\. Morton/, /21 May 1940/, /13 May 1940/], 'Michigan death certificate Anna Goldstein 1940'],
    ['a_mi_death_1948_abraham_jakubowitz', [/Abraham Jakubowitz/, /4226 Buena Vista/, /15 December 1878/, /Morris Jakubowitz/, /Rose \?/, /Machpelah/, /384007/, /10163/, /22 August 1948/], 'Michigan death certificate Abraham Jakubowitz 1948'],
    ['a_mi_death_1943_israel_goldstein', [/Israel Goldstein/, /11354 North Martindale/, /Rebecca Krasner/, /Workmen.s Circle/i, /1879/, /Sarah Malamud/, /11560/, /16 September 1943/], 'Michigan death certificate Israel Goldstein 1943'],
    ['a_djn_1943_israel_goldstein_obituary', [/Goldstein.s Bakery/i, /Dexter Blvd/, /Capt\. David G\. Morton/, /Workmen.s Circle/i, /wife, Rebecca/i], 'Detroit Jewish News Israel Goldstein obituary 1943'],
    ['a_djn_1948_abraham_jakubowitz_obituary', [/Abraham Jakubowitz/, /4226 Buena Vista/, /Maury Jacobs/, /Mrs\. D\. Brame of Toledo/, /M\. A\. Jacobs of New York/, /Machpelah/], 'Detroit Jewish News Abraham Jakubowitz obituary 1948'],
    ['a_icem_charles_tellier_1953', [/SCHOENBERGER, Alfred/, /31\.3\.20/, /15711/, /HK 1284/, /Nikolaus SCHILLER/, /Port of Destination: Santos/, /25TH JULY 1953/], 'Arolsen ICEM nominal roll (Alfred & Eivor, MS Charles Tellier 1953)'],
    ['a_buchenwald_jeno_prisoner_card', [/624/, /52484/, /SCHÖNBERGER, Jenő/], 'Buchenwald prisoner card of Jenő Schönberger'],
    ['a_buchenwald_jeno_deceased_list_its', [/HUNGARIAN/, /52484/, /17\.6\.44/, /Buchenwald-Wille/, /Luftangriff/, /9\.2\.45/], 'Buchenwald deceased list and ITS extract for Jenő'],
    ['a_tjsp_itu_alvara_2017', [/1004177-15\.2017\.8\.26\.0286/, /12 de julho de 2013/, /names withheld/i, /NOT a screenshot/i], 'TJSP Itu alvará sentence transcript plate (2013 death)'],
    ['a_tjpa_eivor_inventory_2011_2014', [/0017693-56\.2001\.8\.14\.0301/, /Dina Claire/, /Haddock Lobo/, /renunciaram/, /28\/04\/2014/, /not a screenshot/i], 'TJPA Belém inventory transcript plate (Eivor)'],
    ['a_dosp_1969_1972_paissandu_merck', [/Largo do Paissandu/, /ARTESANATO MERK/, /1\.816\.159/, /BRASILEIRO/, /Nikolaus Schiller/, /not a screenshot/i], 'DOSP 1969/1972 Largo do Paissandu / Artesanato Merk plate'],
    ['a_gabor_bano_draft_1942', [/Gabor Bano/, /540 Park/, /Alice Bano/, /1887/, /Bátaszék/], 'Gábor Bánó 1942 Old Man’s Draft card'],
    ['a_gabor_bano_queen_elizabeth_1956', [/QUEEN ELIZABETH/, /BANO GABOR/, /523991/, /523339/, /25th SEPT/], 'Gábor Bánó 1956 Queen Elizabeth passenger list'],
    ['a_samuel_friedenthal_census_1905', [/Freidenthal, Samuel/, /bookbinder/, /22 years in US/, /Sofia/, /Sydney/], 'Samuel Friedenthal 1905 New York State Census'],
    ['a_sidney_friedenthal_marriage_1922', [/Sidney Friedenthal/, /Samuel Friedenthal/, /Sophia Katz/, /14980/, /Hylda Michael/], 'Sidney Friedenthal 1922 Lucas County marriage'],
    ['a_braun_katalin_1902_marriage_entry344', [/344/, /Braun Katalin/, /Friedenthal Rafael/, /Katalin Braun/], 'Kecskemét 1902 entry 344 re-read (Braun Katalin)'],
  ];
  for (const [aid, res, label] of artifactCases) {
    await page.goto('file:///' + root + '/site/index.html#artifact=' + aid, { waitUntil: 'load' });
    await page.waitForTimeout(1300);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), 'artifact viewer opens ' + label);
    check(/TRANSCRIPTION/i.test(t), 'artifact viewer shows transcription for ' + label);
    if (aid === 'a_justus_1950_census') await page.screenshot({ path: root + '/site/screenshots/final-artifact-justus-census.png' });
    if (aid === 'a_justus_birth_1913_entry94') await page.screenshot({ path: root + '/site/screenshots/final-artifact-justus-birth.png' });
    await page.keyboard.press('Escape'); await page.waitForTimeout(350);
  }

  // ---- Earlier (pre-Justus) artifact viewers ----
  await page.goto('file:///' + root + '/site/index.html#artifact=a_1950_morton_census', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  t = await page.locator('body').innerText();
  check(/1950 census of the David Morton household/.test(t), 'artifact viewer opens the 1950 Morton census');
  check(/18317 Sorrento/.test(t) && /physician/i.test(t), 'census artifact shows transcription details');
  await page.screenshot({ path: root + '/site/screenshots/final-artifact-viewer.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(500);

  await page.goto('file:///' + root + '/site/index.html#artifact=a_clara_steinbock_death', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  t = await page.locator('body').innerText();
  check(/Steinbock/.test(t) && /1876/.test(t) && /TRANSCRIPTION/i.test(t), 'Clara Steinbock death certificate artifact opens');
  await page.screenshot({ path: root + '/site/screenshots/final-artifact-clara.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);

  const earlierCases = [
    ['a_john_hancock_death_1909', [/John A\. Hancock/, /Boston/, /Miner/, /TRANSCRIPTION/i], 'John A. Hancock 1909 death certificate'],
    ['a_john_hancock_headstone', [/DEC\. 14, 1860/, /JAN\. 16, 1909/, /Lakeside 64/i], 'John A. Hancock headstone'],
    ['a_hancock_kings_county_clipping', [/Kings County Man/, /Greenwich/, /White Rock/, /decoy/i], 'Kings County 1909 newspaper clipping'],
    ['a_hancock_ahnfeldt_marriage_1898', [/John A\. Hancock/, /Clara Ahnfeldt/, /Anna Anderson/, /8 June 1898|June 1898/i], '1898 Silver Bow marriage record'],
    ['a_steinbock_hancock_marriage_1909', [/Carl Ahnfeldt/, /Anna Anderson/, /17 August 1909|18 September 1909/], '1909 Lewis and Clark Steinbock marriage record'],
    ['a_steinbock_remarriage_1918', [/Harry C\. Steinbock/, /Clara Belle Hancock/, /17 June 1918/], '1918 Whatcom remarriage certificate'],
    ['a_charles_lipscombe_death_1953', [/Sewing Machine Mechanic/, /Mary Ann Law/, /30 August 1869/], 'Charles Lipscombe 1953 death certificate'],
    ['a_sarah_lipscombe_death_1945', [/Sarah Ann Lipscombe/, /Edith Short/, /22 August 1870/], 'Sarah Lipscombe 1945 death certificate'],
    ['a_winifred_lipscombe_fix_marriage_1926', [/Winifred Geraldine Lipscombe/, /Sarah Anne Lipscombe/, /97094/], 'Winifred Lipscombe–Leo Fix 1926 marriage certificate'],
    ['a_israel_goldstein_gravestone', [/ISRAEL GOLDSTEIN/, /Moshe Aharon/, /AGE 70/], 'Israel Goldstein gravestone'],
    ['a_hannah_goldstein_gravestone', [/HANNAH GOLDSTEIN/, /Mordechai David/, /AGE 62/], 'Hannah Goldstein gravestone'],
    ['a_abraham_dora_jakubowitz_gravestone', [/ABRAHAM/, /DORA/, /Mordechai David/, /Yisrael Baruch/], 'Abraham and Dora Jakubowitz gravestone'],
  ];
  for (const [aid, res, label] of earlierCases) {
    await page.goto('file:///' + root + '/site/index.html#artifact=' + aid, { waitUntil: 'load' });
    await page.waitForTimeout(1200);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), 'artifact viewer opens ' + label);
    await page.keyboard.press('Escape'); await page.waitForTimeout(300);
  }

  // Timeline sorted ascending
  await page.goto('file:///' + root + '/site/index.html#timeline', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  const years = await page.locator('.t-year, .t-ghost, .t-event').evaluateAll(els => els.map(e => (e.innerText || '').match(/\b(1[5-9]\d\d|20\d\d)\b/)?.[1]).filter(Boolean).map(Number));
  const sorted = years.every((v, i, a) => i === 0 || a[i - 1] <= v);
  check(years.length >= 40, 'timeline renders many events (' + years.length + ')');
  check(sorted, 'timeline events are in ascending year order');
  t = await page.locator('body').innerText();
  check(/The Mortons at 18317 Sorrento, Detroit/.test(t), 'timeline contains the 1950 Morton census event');
  check(/John A\. Hancock is murdered in Helena/.test(t), 'timeline contains the 1909 Hancock murder event');
  check(/Hannah Goldstein and eight children arrive/.test(t), 'timeline contains the 1921 S.S. Finland arrival event');
  check(/David Morton marries Goldye Jakubowitz in Windsor/.test(t), 'timeline contains the 1932 Windsor marriage event');
  check(/György \(George\) Justus is born at Hőgyész/.test(t), 'timeline contains the 1913 Hőgyész birth event');
  check(/Lajos Jusztus marries Friderika Friedenthal at Hőgyész/.test(t), 'timeline contains the 1912 Hőgyész marriage event');
  check(/The Jews of Hőgyész and Harc are deported to Auschwitz/.test(t), 'timeline contains the 1944 Tolna deportation event');
  check(/George R\. Justus dies at Federal Way/.test(t), 'timeline contains the 1995 George Justus death event');
  check(/Roberto Luiz Justus is born at São Paulo/.test(t), 'timeline contains the 1955 São Paulo birth event');
  check(/Rafael Friedenthal dies at Kecskemét/.test(t), 'timeline contains the 1913 Kecskemét death event');
  check(/Hőgyész’s Jewish mother community/.test(t), 'timeline contains the 1929 Hőgyész community event');
  check(/Fredi \(Alfredo\) Schönberger is born at Oradea/.test(t), 'timeline contains the 1920 Fredi/Alfredo birth event');
  check(/Alfredo Schönberger marries Eivor Nilsson at Belém|marriage at Belém in 1953/.test(t), 'timeline/chapter carries the 1953 Belém marriage event');
  check(/Alfred and Eivor Schoenberger sail from Hamburg/.test(t) && /Alfred Schonberger \(Fredi\) dies on 12 July 2013/.test(t), 'timeline contains 1953 voyage and 2013 death events');
  check(/Madalena \(Madeleine\) and Marta Justus arrive|Magdalena \(Madeleine\) and Marta Justus arrive/.test(t) && /George Justus arrives at New York from Geneva/.test(t) && /Peter Gabor Justus is born in Manhattan/.test(t), 'timeline contains 1948 Justus arrivals and Peter birth');
  check(/Madeleine and George Justus become U\.S\. citizens/.test(t) && /Janos, Lidia and Julianna Justus embark at Marseille/.test(t), 'timeline contains 1954 naturalisation and 1949 Florida departure');
  check(/São Paulo foreigner registration card \(R\.E\.\) issued to Alfred Schonberger/.test(t), 'timeline contains the 1953 APESP R.E. event');
  check(/Eivor Theresia Margareta Schönberger is said to have died at Belém/.test(t), 'timeline contains the 2001 Eivor death event');
  check(/“Alfredo Schonberger” publishes a numismatic article/.test(t), 'timeline contains the 2002 SNB article event');
  check(/Magdolna \(Madeleine\) Schönberger is born at Oradea — entry 931/.test(t), 'timeline contains the 1916 Madeleine entry 931 birth event');
  check(/Death of Mrs Mihály Schönberger née Klein Magdolna, aged 73 \(entry 2025\) — not Madeleine/.test(t), 'timeline contains the unrelated 1916 death entry 2025 event');
  check(/Madeleine \(Magdolna\) Schönberger marries Ladislau Krausz at Oradea/.test(t), 'timeline contains the 1935 Krausz marriage event');
  check(/Madeleine and Ladislau Krausz are divorced by the Oradea tribunal/.test(t), 'timeline contains the 1946 Krausz divorce event');
  check(/Madeleine \(Magdolna\) Schönberger marries George Justus at Satu Mare/.test(t), 'timeline contains the 1946 Satu Mare George–Madeleine marriage event');
  check(/Móricz Justus marries Nina Guthmann at Hőgyész/.test(t), 'timeline contains the 1882 Móricz–Nina marriage event');
  check(/József Justus dies at Haifa and is buried in the Sde Yehoshua cemetery/.test(t), 'timeline contains the 1976 József Haifa burial event');
  check(!/entry 431/.test(t) && !/death index entry, Oradea/.test(t), 'timeline no longer shows the removed Magdolna entry-431 birth or death-index events');
  check(/Jenő Schönberger dies at KL Buchenwald-Wille in an air raid/.test(t) && /Jenő Schönberger arrives at Buchenwald as prisoner 52484/.test(t), 'timeline contains the Buchenwald arrival and 1945 death events');
  check(/Jenő Schönberger marries Hani Berger at Oradea \(entry 141\)/.test(t), 'timeline contains the corrected 1914 marriage event');
  await page.screenshot({ path: root + '/site/screenshots/final-timeline.png', fullPage: false });

  // Story chapters
  await page.goto('file:///' + root + '/site/index.html#story/ch1', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /Thomas Tyley Hancock/.test(t), 'story chapter 1 carries Nova Scotia and Riseberga evidence');
  check(/Charles Bromes Lipscombe/.test(t) && /White Rock/.test(t), 'story chapter 1 carries Lipscombe parents and 1909 newspaper clue');
  check(!/the marriage details remain a lead/.test(t), 'story chapter 1 drops the old derivative-only marriage statement');

  await page.goto('file:///' + root + '/site/index.html#story/ch2', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/2 September 1916/.test(t) && /entry 931/.test(t) && /printed page 236/.test(t) && /2 October 1916/.test(t) && /probably an error/i.test(t), 'story chapter 2 carries entry 931, 2 September 1916 and the family 2 October date labelled probably an error');
  check(/Ladislau/.test(t) && /7 May 1935/.test(t) && /9 January 1946/.test(t) && /28 February 1946/.test(t) && /Satu Mare/.test(t) && /entry 2025/.test(t) && /aged 73/.test(t), 'story chapter 2 carries Krausz 1935–1946, George 1946 Satu Mare and unrelated death entry 2025');
  check(/Madeleine Krausz/.test(t) && /5 July 1937/.test(t) && /strongest lead/i.test(t), 'story chapter 2 keeps the Krausz record, Marta’s 1937 birth and Ladislau as strongest lead');
  check(!/No record of Fredi/.test(t) && /Alfredo \(Alfred\) Schönberger/.test(t) && /Klara Koller/.test(t) && /Emeric/.test(t), 'story chapter 2 replaces the old Fredi claim with probable Alfredo, Klara and Emeric');
  check(/18 April 1918/.test(t) && /entry 385/.test(t) && /Magdolna/.test(t) && /Templomtér 13/.test(t) && /Szacsvay u\. 10/.test(t) && /registered on 29 April 1918/.test(t) && /19 December 1946/.test(t), 'story chapter 2 carries entry 385, registration 29 April 1918, Templomtér 13, Szacsvay u. 10 and corrected annotation');
  check(/entry 141/.test(t) && /4 April 1890/.test(t) && /one woman/.test(t) && /parents are documented/i.test(t) && /BH-F-00032-01509-00062/.test(t) && !/not directly proved/i.test(t), 'story chapter 2 carries entry 141, 4 April 1890, one woman documented and non-digitised 1920 register');
  check(/Ella/.test(t) && /11 January 1941/.test(t) && /Schönberger Imre/.test(t) && /unlinked probable brother/i.test(t) && /1984/.test(t) && /1981/.test(t), 'story chapter 2 carries Ella=Gabriella, Imre probable/unlinked and the 1984/1981 Yizkor correction');
  check(!/another Jenő Schönberger/.test(t) && !/their records are not this family/.test(t) && !/No record of Fredi/.test(t) && !/Mr\. Krausz/.test(t) && !/entry 431/.test(t), 'story chapter 2 drops old two-Jenős / no-Fredi / Mr. Krausz / entry 431 statements');

  await page.goto('file:///' + root + '/site/index.html#story/ch3', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Lajos Justus/.test(t) && /Friderica/.test(t) && /Harc/.test(t), 'story chapter 3 names Lajos and Friderica of Harc');
  check(/Blanka/.test(t) && /Sarolta Deutsch/.test(t) && /Paula Fürst/.test(t), 'story chapter 3 names Lajos’s sisters murdered at Auschwitz');
  check(/Erzsébet \(Beila\) Weiss/.test(t) && /4,790/.test(t), 'story chapter 3 records Beila Weiss and the 4,790 Tolna Jews');
  check(/Mor and Nina/.test(t) && /June 1944/.test(t) && /4 October 1989/.test(t) && /Av\. G\. Saville Dodd 642/.test(t), 'story chapter 3 carries Mor/Nina, June 1944 deportation and 1989 PoT address');
  check(/Ella/.test(t) && /1984/.test(t) && /1981/.test(t) && /civil death recorded on 29 April 1945/.test(t), 'story chapter 3 carries Ella, 1984/1981 Yizkor correction and 29 April 1945 civil death');

  await page.goto('file:///' + root + '/site/index.html#story/ch4', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/entry no\. 94/.test(t) && /14 August 1913/.test(t), 'story chapter 4 carries George’s 1913 birth entry no. 94');
  check(/bérkocsis/.test(t) && /Jusztus Lajos/.test(t) && /Friedenthal Friderika/.test(t), 'story chapter 4 names Lajos the cabman and Friderika');
  check(/3 November 1912/.test(t) && /Goitein Verona/.test(t) && /Róza Mandel/.test(t) && /Saul Friedenthal/.test(t) && /Helena Meisel/.test(t), 'story chapter 4 carries the 1912 marriage, Saul Friedenthal/Róza Mandel and OFB Helena Meisel conflict');
  check(/Jakob Justitz/.test(t) && /Rosi Bien/.test(t) && /Abraham Guthmann/.test(t) && /Pepi Weiß/.test(t) && /Ermanno/.test(t) && /Gabor Bano/.test(t) && /11\/978/.test(t), 'story chapter 4 carries OFB grandparents, CDEC brothers and Verona burial plot 11/978');
  check(/20 September 1889/.test(t) && /3 May 1889/.test(t) && /12 September/.test(t), 'story chapter 4 keeps Lajos and Friderica birth-date conflicts');
  check(/2827 30th Avenue W/.test(t) && /frozen-foods/.test(t), 'story chapter 4 carries the 1950 Seattle census and frozen foods');
  check(/Justus Solid Cedar Homes/.test(t) && /28 February 1946/.test(t) && /ten years later/.test(t), 'story chapter 4 carries 1995 obituary titles and 28 February 1946 Satu Mare marriage (obituary 1936 ten years early)');
  check(/Roberto Justus/.test(t) && /probable-strong/.test(t), 'story chapter 4 labels the Roberto Justus link probable-strong');
  check(/DE_1995025934/.test(t) && /cremated/.test(t) && /15 February 1954/.test(t) && /96\/1950/.test(t) && /Jusztus János/.test(t), 'story chapter 4 carries WA death certificate/cremation, 1954 naturalization and 1940 entry court note');
  check(/Sde Yehoshua/.test(t) && /1946 Budapest survivor register/.test(t) && /June 1944/.test(t) && /Satu Mare/.test(t), 'story chapter 4 carries Haifa Sde Yehoshua burial, 1946 survivor register, June 1944 deportation and Satu Mare');
  check(/Hani\/Jani\/Janka Berger/.test(t) && /naming variants of one woman/.test(t) && !/not directly proved/.test(t), 'story chapter 4 states Hani/Jani/Janka are one woman (old not-proved caveat gone)');
  check(!/George is linked to them by convergence/.test(t), 'story chapter 4 drops the old convergence-only parentage claim');
  check(!/No passenger manifest has been found/.test(t), 'story chapter 4 drops the old “no passenger manifest” paragraph');
  check(!/a birth record would make it proof/.test(t), 'story chapter 4 drops the old “a birth record would make it proof” sentence');
  check(/Fredi/.test(t) && /Alfredo Schönberger/.test(t) && /31 March 1920/.test(t) && /Eivor Theresia Margareta Nilsson/.test(t), 'story chapter 4 carries Fredi/Alfredo, 31 March 1920 and Eivor');
  check(/Eugen Schonberger/.test(t) && /Hanna Berger/.test(t) && /Belém/.test(t) && /1953/.test(t), 'story chapter 4 carries APESP parents and the 1953 Belém marriage');
  check(/Eugene, Johanna/.test(t) && /1961/.test(t) && /Sociedade Numismática/.test(t) && /Chevra Kadisha/.test(t), 'story chapter 4 carries 1961 Brazil records, numismatics and cemetery negative');
  check(/not directly proved/.test(t) === false && /three children born 1956–1959/.test(t), 'story chapter 4 drops the old not-proved caveat and withholds children details');
  check(/BH-F-00032-01509-00062/.test(t) && /Sámuel Schönberger/.test(t) && /Johanna Bleier/.test(t) && /Hani\/Jani\/Janka Berger/.test(t), 'story chapter 4 adds non-digitised 1920 register and documented parents Sámuel/Johanna and Hani/Jani/Janka');
  check(/29 March 1914/.test(t) && /not proved by one record using the name Fredi/i.test(t), 'story chapter 4 keeps 1914 marriage and Fredi identity probable-high, not proved');
  check(/12 July 2013/.test(t) && /1004177-15\.2017\.8\.26\.0286/.test(t) && /Charles Tellier/.test(t) && /Largo do Paissandu/.test(t), 'story chapter 4 carries the 1953 voyage, Largo do Paissandu and 12 July 2013 death');
  check(/0017693-56\.2001\.8\.14\.0301/.test(t) && /Dina Claire/.test(t) && /0077274-20\.2012\.8\.26\.0002/.test(t), 'story chapter 4 carries Eivor inventory and namesake exclusion');
  check(/31 January 1948/.test(t) && /18 June 1948/.test(t) && /5 November 1953/.test(t) && /15 February 1954/.test(t), 'story chapter 4 carries 1948 arrivals and 1953/54 naturalisation');
  check(!/Krister|Curt Olov|Curt Olof|Suzanne Margareta|1957-10-29/.test(t), 'story chapter 4 does not name Alfredo/Eivor’s living children');
  check(!/alive in the 2000s/i.test(t) && !/death and burial not found/i.test(t) && !/Natália/.test(t), 'story chapter 4 drops stale Fredi/Natália statements');
  await page.screenshot({ path: root + '/site/screenshots/final-story-ch4.png' });

  await page.goto('file:///' + root + '/site/index.html#story/ch5', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Goldie Jakubowitz Morton/.test(t) && /Częstochowa/.test(t), 'story chapter 5 carries the Goldstein/Jakubowitz narrative');
  check(/S\.S\. Finland/.test(t) && /Mordka/.test(t) && /Morton David Goldstein/.test(t), 'story chapter 5 carries 1921 arrival, Mordka and 1926 declaration');
  check(/16 August 1932/.test(t) && /Windsor/.test(t), 'story chapter 5 carries 1932 Windsor marriage');
  check(/first cousins/.test(t) && /probable \(strong\)/.test(t), 'story chapter 5 labels David-Goldie as probably first cousins');
  check(/unlinked leads only/.test(t) && /not as family members/.test(t), 'story chapter 5 keeps Holocaust candidates unlinked');

  await page.goto('file:///' + root + '/site/index.html#story/ch7', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /Mordechai David/.test(t) && /Windsor/.test(t), 'story chapter 7 names Riseberga, Mordechai David and Windsor');
  check(/Portland, Maine/.test(t) && /S\.S\. Finland/.test(t), 'story chapter 7 carries the Lipscombe and Goldstein crossings');
  check(/284 souls/.test(t) && /Kecskemét/.test(t) && /Goitein/.test(t), 'story chapter 7 carries Hőgyész 284 souls, Kecskemét and Goitein');
  check(/2827 30th Avenue W/.test(t) && /frozen-foods/.test(t), 'story chapter 7 carries the 1950 Seattle address and frozen foods');
  check(/Belém and São Paulo/.test(t) && /marriage at Belém in 1953/.test(t) && /1961/.test(t), 'story chapter 7 carries Belém, São Paulo, the 1953 marriage and the 1961 visit');
  check(/ICEM PEP movement/.test(t) && /Nikolaus Schiller/.test(t) && /three children born 1956–1959/.test(t) && /Charles Tellier/.test(t), 'story chapter 7 summarizes ICEM voyage, Schiller sponsor and redacted children');
  check(/12 July 2013/.test(t) && /0017693-56\.2001\.8\.14\.0301/.test(t) && /Katalin Braun/.test(t) && /Goitein Jónás/.test(t), 'story chapter 7 carries 2013 death, Belém inventory, Katalin Braun and Eperjes Goitein lead');
  check(/entry 931/.test(t) && /entry 2025/.test(t) && /Templomtér 13/.test(t) && /Szacsvay u\. 10/.test(t) && /Magdolna/.test(t) && /Ladislau Krausz/.test(t) && /Satu Mare/.test(t), 'story chapter 7 Oradea paragraph carries entry 931, entry 2025, Templomtér 13, Szacsvay u. 10, Ladislau Krausz and Satu Mare');
  check(/Wille/.test(t) && /9 February 1945/.test(t) && /one woman under naming variants/.test(t) && /11\/978/.test(t) && /Sde Yehoshua/.test(t), 'story chapter 7 carries Wille 1945, one-woman naming variants, plot 11/978 and Sde Yehoshua');

  await page.goto('file:///' + root + '/site/index.html#story/ch8', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/unlinked leads only/.test(t) && /DDSS/.test(t), 'story chapter 8 explains new sources and unlinked Holocaust leads');
  check(!/when David arrived and naturalized/.test(t), 'story chapter 8 drops the resolved arrival/naturalization question');
  check(/entry 94/.test(t) && /entry 34/.test(t), 'story chapter 8 explains the entry 94 / entry 34 correction');
  check(/9 February 1913/.test(t), 'story chapter 8 warns about the same-name cousin György Justus');
  check(!/When did the Justus family land in New York/.test(t), 'story chapter 8 drops the resolved Justus arrival question');
  check(/probable-strong/.test(t) && /aircraft manifests/.test(t) && /31 January 1948/.test(t) && /18 June 1948/.test(t), 'story chapter 8 keeps the 1948 air-arrival reading, dates and Roberto probable-strong link');
  check(/12 July 2013/.test(t) && /Charles Tellier/.test(t) && /Katalin Braun/.test(t) && /Buchenwald/.test(t) && /52484/.test(t), 'story chapter 8 explains the strategy-pass ICEM, 2013 death, Buchenwald and Katalin Braun findings');
  check(/12611449/.test(t) && /Vulcania/.test(t) && /Eperjes/.test(t) && /Marta Justus Hancock/.test(t), 'story chapter 8 records YV 12611449 caveat, Krausz homonym, Eperjes lead and 1960 namesake question');
  check(/The browser re-pass of 25 December 2026 went back to the register images/.test(t) && /the entry is her own birth record/.test(t) && /proved on the image to be entry 2025/.test(t) && /is withdrawn/.test(t), 'story chapter 8 explains the browser re-pass corrections (entry 931 own birth record, entry 2025 unrelated, withdrawal of old separation)');
  check(/downloaded and read three Oradea register images/.test(t) && /catalogued but not digitised/.test(t) && /read only in snippets/.test(t), 'story chapter 8 distinguishes read register images from indices/unread 1920 register/snippets');
  check(/Who was Marta Justus’s biological father/.test(t) && /Ladislau/.test(t) && /BH-F-00032-01509-00062/.test(t) && !/Where is Madeleine's own birth record/.test(t) && !/Is Hani\/Hanni Berger/.test(t), 'story chapter 8 opens questions on Marta’s father and the 1920 register; old birth-record/Hani questions removed');
  check(/Klara Koller née Schönberger and Emeric Schönberger are named only/.test(t) && /Yizkor/.test(t) && /6 January 1915/.test(t) && /The Yizkor “Ella” is Gabriella/.test(t) && /“Schönberger Imre”/.test(t), 'story chapter 8 narrows the sibling question, identifies Ella=Gabriella and keeps Imre probable/unlinked');
  check(/Saul Friedenthal/.test(t) && /Helena Meisel/.test(t) && /DE_1995025934/.test(t) && /Sde Yehoshua/.test(t) && /96\/1950/.test(t) && /Guttmann Linka/.test(t), 'story chapter 8 records the Justus re-pass corrections');
  check(!/another Jenő Schönberger in Oradea/.test(t) && !/their records are not this family/.test(t) && !/must not be confused with a different Jenő/.test(t) && !/Who was Mr\. Krausz/.test(t), 'story chapter 8 drops old other-Jenő and Mr. Krausz statements');
  check(!/Who were Madeleine's other two siblings/.test(t) && !/Who were Madeleine’s other two siblings/.test(t), 'story chapter 8 drops the old unnamed-sibling question');
  check(/Alfred Schonberger \(id 3272994/.test(t) && /Novi Sad/.test(t) && /are unlinked candidates/.test(t), 'story chapter 8 carries Fredi lookalike warnings and unlinked Yizkor Imre/Ella');
  check(/three living children \(born 1956–1959\) are not named in this archive/.test(t), 'story chapter 8 states living children are not named');
  await page.screenshot({ path: root + '/site/screenshots/final-story-ch8.png' });

  // Places: new places present in the list/panel
  await page.goto('file:///' + root + '/site/index.html#places', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  t = await page.locator('body').innerText();
  check(/Częstochowa/.test(t) && /Toronto/.test(t), 'places view includes Częstochowa and Toronto');
  check(/Wolfville/.test(t) && /Riseberga/.test(t) && /Windsor/.test(t), 'places view includes Wolfville, Riseberga and Windsor');
  check(/Pécs/.test(t) && /Kecskemét/.test(t), 'places view includes Pécs and Kecskemét');
  check(/São Paulo/.test(t) && /New York/.test(t) && /Budapest/.test(t), 'places view includes São Paulo, New York and Budapest');
  check(/Belém/.test(t) && /Rio de Janeiro/.test(t) && /Satu Mare/.test(t) && /Haifa/.test(t), 'places view includes Belém, Rio de Janeiro, Satu Mare and Haifa');
  check(/Stockholm/.test(t) && /Hamburg/.test(t) && /Buchenwald/.test(t) && /Marseille/.test(t), 'places view includes new Stockholm, Hamburg, Buchenwald and Marseille');
  await page.screenshot({ path: root + '/site/screenshots/final-places.png' });

  for (const [plid, res, label] of [
    ['stockholm', [/29 October 1929/, /12 May 1952/, /15711/, /ICEM/], 'Stockholm place panel'],
    ['hamburg', [/25 July 1953/, /Charles Tellier/, /Santos/, /Nikolaus Schiller/], 'Hamburg place panel'],
    ['buchenwald', [/52484/, /17 June 1944/, /9 February 1945/, /Buchenwald-Wille/, /Luftangriff/], 'Buchenwald place panel'],
    ['marseille', [/3 April 1949/, /Florida/, /Janos/, /Lidia/], 'Marseille place panel'],
  ]) {
    await page.goto('file:///' + root + '/site/index.html#places/place=' + plid, { waitUntil: 'load' });
    await page.waitForTimeout(1500);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), label + ' carries strategy-pass history');
    await page.keyboard.press('Escape'); await page.waitForTimeout(250);
  }

  await page.goto('file:///' + root + '/site/index.html#places/place=satu_mare', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/28 February 1946/.test(t) && /68-1946/.test(t) && /Madeleine/.test(t) && /George/.test(t), 'Satu Mare place panel carries the 28 February 1946 marriage');
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=haifa', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/28 July 1976/.test(t) && /Sde Yehoshua/.test(t) && /József/.test(t), 'Haifa place panel carries József’s 1976 death and Sde Yehoshua burial');
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=hovgyesz', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/284 souls/.test(t) && /Goitein/.test(t), 'Hőgyész place panel carries the 1929 community and rabbi Goitein');
  check(/entry no\. 94/.test(t) && /3 November 1912/.test(t), 'Hőgyész place panel carries entry 94 and the 1912 marriage');
  check(/Auschwitz/.test(t) && /Kaposvár/.test(t) && /4,790/.test(t), 'Hőgyész place panel carries the 1944 deportation and 4,790 figure');
  await page.screenshot({ path: root + '/site/screenshots/final-place-hogyesz.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=oradea', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/entry 931/.test(t) && /entry 2025/.test(t) && /Templomtér 13/.test(t) && /Szacsvay u\. 10/.test(t), 'Oradea place panel carries entry 931, entry 2025, Templomtér 13 and Szacsvay u. 10');
  check(/Ladislau Krausz/.test(t) && /Satu Mare/.test(t) && /28 February 1946/.test(t) && /9 February 1945/.test(t) && /Wille/.test(t) && /00062/.test(t) && /aged 73/.test(t), 'Oradea place panel carries Krausz, Satu Mare 1946, Wille 1945, 1920 register and unrelated entry 2025');
  await page.screenshot({ path: root + '/site/screenshots/final-place-oradea-pass2.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=belem', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Vigda 1953/.test(t) && /Eivor/.test(t) && /20 March 2001/.test(t) && /Guamá/.test(t), 'Belém place panel carries 1953 marriage, Eivor death and Jewish cemeteries');
  check(/Camexim/.test(t) && /inapta/i.test(t) && /not a death record/i.test(t), 'Belém place panel carries Camexim CNPJ and inapta-is-not-death caveat');
  check(/0017693-56\.2001\.8\.14\.0301/.test(t) && /Dina Claire/.test(t) && /8 May 2012/.test(t) && /28 April 2014/.test(t), 'Belém place panel carries Eivor inventory and court dates');
  await page.screenshot({ path: root + '/site/screenshots/final-place-belem.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=rio_de_janeiro', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/31 March 1920/.test(t) && /1953/.test(t) && /1961/.test(t) && /Sigmund and Irene/.test(t), 'Rio place panel carries Alfred 1953, Madeleine 1961 and excluded namesake');
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=sao_paulo', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Alfred Schonberger/.test(t) && /Sociedade Numismática/.test(t) && /Chevra Kadisha/.test(t) && /2062279|Eivor/.test(t), 'São Paulo place panel carries APESP indices, SNB and cemetery caveats');
  check(/Largo do Paissandu/.test(t) && /Artesanato Merk/.test(t) && /12 July 2013/.test(t) && /Atibaia/.test(t) && /Nalle Nil/.test(t), 'São Paulo place panel carries Fredi life, 2013 death, Atibaia and Nalle Nil');
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  // ---- C2 artifact viewers ----
  const c2ArtifactCases = [
    ['a_sidney_wwi_draft_1918', [/Sidney Archobold Hancock/, /2624 Western/, /May 19 1899/, /Mrs Clarabell Steinbock/, /Instructor, Quarter Master/, /Freddie O/], 'Sidney Archobold Hancock WWI draft card 1918'],
    ['a_hancock_1871_census', [/Household 53/, /Maria/, /52/, /Jane/, /Charles A\./, /Thomas T\./, /John/, /12/, /Church of England/], '1871 census manuscript Wolfville page 15'],
    ['a_hancock_1900_soundex', [/H522/, /John A\./, /514/, /Dec\. 1862/, /Feb\. 1876/, /Sweden/, /Sydney A\./, /May 1899/, /Montana/], '1900 Soundex card H522 page n1231'],
    ['a_school_census_jack_lipscombe_1921_1926', [/1921/, /1922/, /1923/, /1925/, /1926/, /Jack W\. Lipscombe/, /R\.F\.D\. 4/, /July 3 1914/, /indexed as Charles|indexed.*Charles/i], 'Mount View school censuses 1921–1926 for Jack Lipscombe'],
    ['a_florence_bacon_marriage_1917', [/S\. E\. Bacon/, /Florence Lipscombe/, /17 February 1917/, /Orchard, Kitsap/, /1308/, /J\. H\. Byrne/], 'Florence Lipscombe–S. E. Bacon 1917 marriage certificate'],
    ['a_harry_steinbock_drafts', [/Harry Clark Steinbock/, /2624 Western/, /Roxy Wet Wash|truck driver/i, /1942/, /1612–30th/, /S\. A\. Hancock/, /107–NW 83rd/, /Goodwill Industries/], 'Harry Clark Steinbock WWI and WWII draft cards'],
    ['a_harry_steinbock_death_cert', [/Harry Clark Steinbock/, /10 March 1949/, /Snohomish/, /Woodbury, New Jersey/, /Martha Rantz/, /Frances B\. Steinbock/, /Acacia/, /State File 5400/], 'Harry Clark Steinbock 1949 death certificate'],
    ['a_ad67_wingen_1811_birth_marsal', [/François Charles/, /16 février|16 February/i, /Louis Marsal/, /quarante-deux|cultivateur/i, /Madelaine/, /Kochert/, /Léonard Walther/, /Sébastien Kochert/], 'Wingen 1811 birth acte no. 4'],
    ['a_ad67_wingen_1834_marriage_marsal_schantz', [/François Charles Marsal/, /Françoise Schantz/, /22 Septembre|22 September/i, /Jean George Schantz/, /Marguerithe Dentzel/, /aubergiste/, /George Frey/, /Jean Marsal/], 'Wingen 1834 marriage acte no. 9'],
    ['a_ad67_wingen_1841_naissance_table_marsal', [/Marsal \| Chrétien \| 9 \| Juin \| 9 \| 10/, /Chrétien Marsal|Marsal Chrétien/i, /9 June 1841/, /not found/], 'Wingen 1841 births table row for Chrétien Marsal'],
    ['a_hornbach_blum_nunold_ocr_plate', [/Einwohner von Hornbach/, /NUNOLD Johannes/, /1812 in Hornbach/, /10 Mär 1840/, /8 Aug 1840/, /Johann Heinrich Nunold/, /16 Aug 1824/, /NOT A SCREENSHOT OR SCAN/i], 'Hornbach Blum OCR transcript plate'],
    ['a_seneca_directory_1894_plate', [/Marshall Christian/, /1841 in France/, /Washington cor Lincoln/, /NUNNOLD BROTHERS/, /113 and 115 Fall/, /Edwin P\. Mackin/, /NOT A SCREENSHOT OR SCAN/i], 'Seneca County 1894 directory OCR transcript plate'],
    ['a_toledo_phone_1950_plate', [/Boyer Paul J 3927 Drexel/, /Nunnold Harold W 2424 Lawton/, /Nunnold H 446 Crittenden/, /NOT A SCREENSHOT OR SCAN/i], 'Toledo 1950 telephone directory OCR transcript plate'],
    ['a_goldie_morton_obit_1971', [/GOLDIE MORTON, 16215 Oxley/, /died June 8/, /Dr\. David/, /Dr\. Carl of Fort Ord/, /Marian\) Shapiro of Cleveland/, /Hannah/], 'Goldie Morton obituary 11 June 1971'],
    ['a_marian_shapiro_headstone', [/BELOVED/, /WIFE & MOTHER/, /MARIAN SHAPIRO/, /1939/, /1978/, /Zion Memorial Park/], 'Marian Shapiro headstone, Zion Memorial Park'],
    ['a_goldsteins_bakery_1936', [/Goldstein.s Bakery/i, /10230 Dexter/, /TOWNSEND 8-4929|Townsend 8-4929/i, /first anniversary/i, /GOLDSTEIN.S BAKERY/], 'Goldstein’s Bakery 1936 anniversary article and ad'],
    ['a_jakubowitz_cooperative_bakery_1936', [/A\. JAKUBOWITZ/, /Co-operative Bakery/i, /9404 Oakland/, /19 December|December 19/i, /30 Years|30 years/], 'A. Jakubowitz Co-operative Bakery 1936 ad and article'],
    ['a_rose_jacobs_ss5_numident_plate', [/ROSE SARAH GOLDSTEIN/, /HANNAH/, /JAKUBOWICZ/, /ISRAEL/, /GOLDSTEIN/, /CZENETOCHOWA/, /01\/23\/1912|23 January 1912/i, /364-60-7642|364607642/, /NOT A SCREENSHOT OR SCAN/i], 'Rose S. Jacobs NUMIDENT SS-5 abstract plate'],
  ];
  for (const [aid, res, label] of c2ArtifactCases) {
    await page.goto('file:///' + root + '/site/index.html#artifact=' + aid, { waitUntil: 'load' });
    await page.waitForTimeout(1400);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), label);
  }

  // ---- C2 story chapters ----
  await page.goto('file:///' + root + '/site/index.html#story/ch1', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Sidney Archobold Hancock/.test(t) && /Archobold/.test(t) && /9 September 1918/.test(t) && /2624 Western/.test(t), 'C2 chapter 1 carries the WWI draft card and Archobold spelling');
  check(/household 53/.test(t) && /514 Eighth Ave/.test(t) && /probable \(strongly supported, B\+\)/i.test(t), 'C2 chapter 1 carries 1871 manuscript and 1900 Soundex');
  check(/25 June 1887/.test(t) && /Barkåkra/.test(t) && /Amerika/.test(t), 'C2 chapter 1 carries Clara’s 25 June 1887 Barkåkra departure');
  check(/Mount View School District 120/.test(t) && /R\.F\.D\. 4/.test(t) && /1923/.test(t), 'C2 chapter 1 carries Jack’s Mount View school censuses');
  check(/Martha Rantz/.test(t) && /Frances B\. Steinbock/.test(t) && /Acacia, Seattle/.test(t), 'C2 chapter 1 carries Harry Steinbock drafts/death and conflict');
  check(!/still appears in no primary record/i.test(t), 'C2 chapter 1 drops stale “Archibald unproven” statement');

  await page.goto('file:///' + root + '/site/index.html#story/ch5', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/11 June 1971/.test(t) && /16215 Oxley/.test(t) && /Fort Ord/.test(t) && /Marian\) Shapiro of Cleveland/.test(t), 'C2 chapter 5 carries Goldie’s 1971 obituary');
  check(/Marian Morton Shapiro|Marian Shapiro/.test(t) && /Zion Memorial Park/.test(t) && /compiled/i.test(t), 'C2 chapter 5 carries Marian Shapiro and compiled-date caveat');
  check(/364607642/.test(t) && /Hannah Jakubowicz/.test(t) && /23 January 1912/.test(t) && /23 February 1912/.test(t), 'C2 chapter 5 carries SS-5 corroboration and date conflict');
  check(/10230 Dexter/.test(t) && /9404 Oakland/.test(t) && /Co-operative Bakery/i.test(t) && /30 years/i.test(t), 'C2 chapter 5 carries the two 1936 bakeries');
  check(/Mollie Gelberg/.test(t) && /Carl Goldstein/.test(t) && /Mendel Jakubowicz/.test(t) && /not linked/i.test(t), 'C2 chapter 5 carries family notices and unlinked Mendel family');

  await page.goto('file:///' + root + '/site/index.html#story/ch6', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Einwohner von Hornbach/.test(t) && /Johannes Nunold/.test(t) && /Anna Maria Dietrich/.test(t) && /8 August 1840/.test(t), 'C2 chapter 6 carries Nunnold Hornbach parents');
  check(/first cousins, not his siblings/i.test(t) && /Johann Heinrich Nunold/.test(t) && /Anna Maria Bickel/.test(t) && /Heinrich Nunold/.test(t) && /Barbara Koch/.test(t), 'C2 chapter 6 carries first cousins and earlier Nunnold/Bickel generations');
  check(/2126594/.test(t) && /2126816/.test(t) && /Marsal Chrétien/.test(t) && /Jean George Schantz/.test(t) && /Marguerithe Dentzel/.test(t), 'C2 chapter 6 carries Wingen 1811/1834/1841 registers');
  check(/1894 Reference business directory/.test(t) && /NUNNOLD BROTHERS/.test(t) && /Edwin P\. Mackin/.test(t) && /3927 Drexel/.test(t), 'C2 chapter 6 carries Seneca directory, Nunnold–Mackin clue and 1950 Toledo phone');
  check(/Book Five/.test(t) && /native of Montreal/.test(t) && /Laderounte/.test(t) && /no dates/i.test(t), 'C2 chapter 6 carries Book Five/Old Cathedral transcriptions');

  await page.goto('file:///' + root + '/site/index.html#story/ch7', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Wingen, Hornbach and Hanviller/.test(t) && /25 June 1887/.test(t) && /household 53/.test(t) && /514 Eighth Ave/.test(t), 'C2 chapter 7 place text carries Wingen/Hornbach, 1887 and census findings');
  check(/Goldie.s obituary/i.test(t) && /Zion Memorial Park/.test(t) && /10230 Dexter/.test(t) && /9404 Oakland/.test(t), 'C2 chapter 7 carries Detroit/Cleveland geography');

  await page.goto('file:///' + root + '/site/index.html#story/ch8', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/strategy pass C2/i.test(t) && /Archobold/.test(t) && /household 53/.test(t) && /Einwohner von Hornbach/.test(t), 'C2 chapter 8 explains the strategy pass C2');
  check(/364607642/.test(t) && /11 June 1971/.test(t) && /compiled-only/i.test(t), 'C2 chapter 8 carries SS-5, obituary and compiled-only caveat');
  check(/1901 Częstochowa marriage act 51/.test(t) && /Brame/.test(t) && /Workmen.s Circle vs Clover Hill/i.test(t) && /no Holocaust victim/i.test(t), 'C2 chapter 8 keeps negatives and open items');
  check(/John W\. Lipscombe/.test(t) && /Catherine E\. Potter/.test(t) && /unassigned lead/i.test(t), 'C2 chapter 8 records the 1940 Lipscombe–Potter lead as unassigned');
  check(!/Wingen acts were not viewed/i.test(t) && !/no record names Henry.s father/i.test(t), 'C2 chapter 8 drops superseded Wingen/Nunnold statements');

  // ---- C2 place panels ----
  const c2PlaceCases = [
    ['wolfville', [/household 53/, /1871 census manuscript/, /514 Eighth Ave/, /Soundex/], 'Wolfville place panel'],
    ['wingen', [/2126594/, /2126816/, /2126625/, /Marsal Chrétien/, /Jean George Schantz/, /Kriegsheim/], 'Wingen place panel'],
    ['rochester', [/Johannes Nunold/, /Anna Maria Dietrich/, /first cousins/, /Johann Heinrich Nunold/, /Anna Maria Bickel/, /Heinrich Nunold/, /Barbara Koch/], 'Rochester place panel'],
    ['waterloo', [/1894 Reference business directory/, /Marshall Christian/, /NUNNOLD BROTHERS/, /Edwin P\. Mackin/, /grade C/i], 'Waterloo place panel'],
    ['seattle', [/2624 Western/, /1612–30th/, /Mount View School District 120/, /R\.F\.D\. 4/, /Acacia, Seattle/, /5 November 1953/, /15 February 1954/, /Washington Memorial Park/, /SeaTac/], 'Seattle place panel'],
    ['montana', [/Soundex/, /514 Eighth Ave/, /E\.D\. 25|ED 25/i, /Feb(ruary)? 1876/, /20 December 1862|Dec 1862/i], 'Montana place panel'],
    ['toledo', [/3927 Drexel/, /2424 Lawton/, /1950/, /2266 Scottwood/], 'Toledo place panel'],
    ['detroit', [/Goldie Morton/, /11 June 1971/, /10230 Dexter/, /9404 Oakland/, /Marian Shapiro/, /NUMIDENT SS-5|Hannah Jakubowicz/, /Zion Memorial Park/], 'Detroit place panel'],
    ['vincennes', [/Book Five/, /Charles Co\. C 143rd Ind Inf/i, /no dates/i, /native of Montreal/, /Laderounte/], 'Vincennes place panel'],
    ['riseberga', [/25 June 1887/, /Barkåkra/, /Amerika/, /DDSS/], 'Riseberga/Barkåkra place panel'],
    ['czestochowa', [/364607642/, /23 January 1912/, /23 February 1912/, /Hannah Jakubowicz/, /Imperva/], 'Częstochowa place panel'],
  ];
  for (const [plid, res, label] of c2PlaceCases) {
    await page.goto('file:///' + root + '/site/index.html#places/place=' + plid, { waitUntil: 'load' });
    await page.waitForTimeout(2200);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), label + ' carries C2 history');
    await page.keyboard.press('Escape'); await page.waitForTimeout(250);
  }

  // ---- Pass B story chapters, Austin place panel and timeline ----
  await page.goto('file:///' + root + '/site/index.html#story/ch1', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  for (const [rx, label] of [
    [/Jack Wilfred Lipscombe/, 'chapter 1 names Jack Wilfred Lipscombe'],
    [/3 July 1914/, 'chapter 1 gives Jack 3 July 1914'],
    [/8 February 2008/, 'chapter 1 gives Jack 8 February 2008'],
    [/26 December 1955/, 'chapter 1 gives Winifred 26 December 1955'],
    [/ED 40-59/, 'chapter 1 gives 1950 ED 40-59'],
    [/house 107/i, 'chapter 1 gives house 107'],
    [/no John Hancock child/i, 'chapter 1 says no John Hancock child in 1940/1950'],
    [/MyHeritage/, 'chapter 1 notes unsupported MyHeritage John snippet'],
    [/Robert F\./, 'chapter 1 keeps Robert F. vs S. conflict'],
    [/Jacqueline Ziegler/, 'chapter 1 names Jacqueline Ziegler'],
    [/enumerator\/index inconsistency/i, 'chapter 1 records sex-field inconsistency'],
    [/Archibald/, 'chapter 1 keeps Archibald unproven'],
    [/Paulsen/, 'chapter 1 carries Paulsen omission caution'],
  ]) check(rx.test(t), label);
  check(!/said there were no other children/i.test(t) && !/Charles and Sarah had only three children/i.test(t) && /Jack Wilfred/.test(t), 'chapter 1 drops the old three-children-only Lipscombe claim');

  await page.goto('file:///' + root + '/site/index.html#story/ch5', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  for (const [rx, label] of [
    [/Rose Prumnicki/, 'chapter 5 names Rose Prumnicki'],
    [/Rebecca Krasner/, 'chapter 5 records Israel wife Rebecca Krasner/Krasnow'],
    [/Workmen.s Circle/i, 'chapter 5 gives Workmen Circle burial'],
    [/Clover Hill/, 'chapter 5 keeps Clover Hill conflict'],
    [/1901/, 'chapter 5 gives 1901 Częstochowa marriage act 51'],
    [/act 51/, 'chapter 5 gives act 51'],
    [/probable \(strong\)/, 'chapter 5 labels sibling link probable (strong)'],
    [/not proved/, 'chapter 5 keeps not proved caveat'],
    [/Brame/, 'chapter 5 names Brame lead'],
    [/M\. A\. Jacobs/, 'chapter 5 names M. A. Jacobs lead'],
    [/no victim/i, 'chapter 5 says no Holocaust victim proved'],
    [/Michigan death certificate/i, 'chapter 5 cites Michigan death certificates'],
    [/Goldstein.s Bakery/i, 'chapter 5 records Goldstein bakery'],
    [/21 August 1948/, 'chapter 5 gives Abraham death 21 August 1948'],
    [/Mordka Dawid/, 'chapter 5 maps Mordka Dawid'],
    [/Abram Icyk/, 'chapter 5 maps Abram Icyk candidate'],
    [/Sura Rojza/, 'chapter 5 maps Sura Rojza'],
  ]) check(rx.test(t), label);

  await page.goto('file:///' + root + '/site/index.html#story/ch6', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  for (const [rx, label] of [
    [/Catherine Mackin his wife/i, 'chapter 6 quotes the Marshall/Mackin headstone'],
    [/1847 – 1914/, 'chapter 6 gives Catherine Mackin 1847–1914'],
    [/Mrs\. Henry Nunnold, of Detroit/i, 'chapter 6 quotes the 1914 obituary naming Mrs Henry Nunnold'],
    [/original SS-5/i, 'chapter 6 keeps original SS-5 caveat'],
    [/143rd Indiana Infantry/i, 'chapter 6 records Charles Boyer 143rd Indiana'],
    [/Mount Calvary/, 'chapter 6 records Charles Boyer Mount Calvary burial'],
    [/Fichier Origine/, 'chapter 6 cites Fichier Origine'],
    [/Arthur Tessier/, 'chapter 6 gives Arthur Tessier'],
    [/Marie Sajot/, 'chapter 6 corrects Marie Sajot'],
    [/Pierre You/, 'chapter 6 records Pierre You'],
    [/Neuhornbach/, 'chapter 6 records Neuhornbach Nunnold link'],
    [/26 June 1900/, 'chapter 6 gives Nunnold-Marshall marriage 26 June 1900'],
    [/Harold W\. Nunnold/, 'chapter 6 records Harold W. Nunnold probable son'],
    [/Louis Marsal/, 'chapter 6 gives Louis Marsal'],
    [/Kriegsheim/, 'chapter 6 carries Kriegsheim caution'],
    [/not proved/i, 'chapter 6 keeps probable/not proved caveats'],
  ]) check(rx.test(t), label);

  await page.goto('file:///' + root + '/site/index.html#story/ch7', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Jack Wilfred/.test(t) && /26 December 1955/.test(t) && /Austin, Texas/.test(t), 'chapter 7 carries Jack, Winifred 1955 and Austin');
  check(/1950 census/i.test(t) && /40-59/.test(t) && /house 107/i.test(t), 'chapter 7 carries the 1950 Hancock household geography');

  await page.goto('file:///' + root + '/site/index.html#story/ch8', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  for (const [rx, label] of [
    [/Michigan death certificates/i, 'chapter 8 cites the Michigan death certificates'],
    [/Fichier Origine/, 'chapter 8 cites Fichier Origine transcriptions'],
    [/Prumnicki/, 'chapter 8 carries Prumnicki'],
    [/1950 census sheet/i, 'chapter 8 cites the 1950 census sheet'],
    [/Robert F\./, 'chapter 8 carries Robert F./S. conflict'],
    [/Archibald/, 'chapter 8 notes Archibald unproven'],
    [/not proved/i, 'chapter 8 keeps not-proved caveats'],
    [/probable \(strong\)/, 'chapter 8 labels Hannah-Abraham probable (strong)'],
    [/Neuhornbach/, 'chapter 8 carries Neuhornbach'],
    [/SS-5/, 'chapter 8 carries SS-5 caveat'],
    [/Krasner/, 'chapter 8 carries Rebecca Krasner lead'],
    [/Clover Hill/, 'chapter 8 keeps Clover Hill/Workmen Circle conflict'],
  ]) check(rx.test(t), label);
  check(!/The case is strong but not closed/.test(t), 'chapter 8 drops the old Mary Catherine not-closed question');
  check(/Mary Catherine Marshall.s parentage is now proved/i.test(t), 'chapter 8 states Mary Catherine parentage proved at derivative level');

  await page.goto('file:///' + root + '/site/index.html#places/place=austin', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Austin/.test(t) && /Jack Wilfred Lipscombe/.test(t) && /Austin Memorial Park/.test(t) && /8 February 2008/.test(t), 'Austin place panel carries Jack Lipscombe burial');
  await page.screenshot({ path: root + '/site/screenshots/final-place-austin.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#timeline', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/The Hancocks in the 1950 census/.test(t) && /Jack Wilfred Lipscombe is born/.test(t), 'timeline contains 1950 Hancock census and Jack Lipscombe birth events');
  check(/Winifred Geraldine Lipscombe Fix dies/.test(t) && /Jack Wilfred Lipscombe dies/.test(t), 'timeline contains Winifred 1955 and Jack 2008 death events');
  check(/143rd Indiana Infantry/.test(t) && /Goldsztejn and Chana Jakubowicz marry/.test(t), 'timeline contains Charles Boyer Civil War and 1901 Częstochowa marriage events');
  check(/Urbain Tessier dit Lavigne is baptized/.test(t) && /Pierre You de La Découverte dies/.test(t), 'timeline contains deep-ancestry events');

  // ---- Pass B book.html text ----
  await page.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await page.waitForTimeout(1400);

  // Evidence panel counts
  await page.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  await page.locator('#evidenceOpen').click(); await page.waitForTimeout(900);
  t = await page.locator('body').innerText();
  check(/Sources/.test(t) && /\b327\b/.test(t), 'Sources panel shows 327 sources');
  check(/APESP Delegacia index/.test(t) && /Segerstedt genealogy/.test(t) && /Oradea civil marriage register 1914, entry 141/.test(t), 'Sources panel lists Fredi/APESP/Segerstedt and the 1914 marriage source');
  check(/X167/.test(t) || /Same-name public traces in Brazil/.test(t) || /pre-Brazil transit check/.test(t), 'Sources panel includes the latest Fredi sources');
  check(/marginal annotations \(Romanian\)/i.test(t) || /Ladislau Krausz/.test(t), 'Sources panel includes the entry 931 annotations source X168');
  check(/Online-OFB Hőgyész|Gravez|DE_1995025934/.test(t), 'Sources panel includes the browser re-pass sources (OFB, Gravez, WA death certificate)');
  check(/1950 U\.S\. Census, Seattle, ED 40-59|Sidney and Violet Hancock household/.test(t), 'Sources panel includes the 1950 Hancock census source X184');
  check(/Jack Wilfred Lipscombe/.test(t) && /Marshall.*Catherine Mackin|Christian Marshall \(9 Jun/.test(t), 'Sources panel includes Jack Lipscombe and Marshall headstone sources');
  check(/Michigan Certificate of Death|Certificate of Death — Anna|Anna \(Hannah\) Goldstein/.test(t) || /Morton.*re-pass/.test(t) || /Michigan death/.test(t), 'Sources panel includes the new Michigan death certificate sources');
  check(/Fichier Origine/.test(t) && /Geneanet/.test(t), 'Sources panel includes Fichier Origine and Geneanet sources');
  check(/ICEM nominal roll/.test(t) && /TJSP Foro de Itu/.test(t) && /TJPA 8ª Vara Cível/.test(t) && /Buchenwald/.test(t), 'Sources panel includes strategy-pass ICEM, TJSP, TJPA and Buchenwald sources');
  check(/1948 New York arrivals/.test(t) && /Bonney-Watson obituary/.test(t) && /Vulcania/.test(t), 'Sources panel includes 1948 arrivals, Marta obituary and Krausz homonym sources');
  check(/Sidney Archobold Hancock|WWI Draft Registration Card/.test(t) && /Einwohner von Hornbach/.test(t) && /Goldie Morton obituary/.test(t) && /NUMIDENT SS-5/.test(t) && /Zion Memorial Park/.test(t), 'Sources panel includes C2 draft card, Hornbach, Goldie obituary, SS-5 and Marian Shapiro sources');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);

  // book.html
  const bp = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const berr = [];
  bp.on('console', m => { if (m.type() === 'error') berr.push(m.text()); });
  bp.on('pageerror', e => berr.push('PAGEERROR: ' + e.message));
  await bp.goto('file:///' + root + '/site/book.html', { waitUntil: 'load' });
  await bp.waitForTimeout(1500);
  const bt = await bp.locator('body').innerText();
  check(/Goldie Jakubowitz Morton/.test(bt) && /Częstochowa/.test(bt), 'book.html includes the Morton/Goldstein story');
  check(/Riseberga/.test(bt) && /S\.S\. Finland/.test(bt) && /Windsor/.test(bt), 'book.html includes the follow-up evidence');
  check(/Goitein/.test(bt) && /entry no\. 94/.test(bt) && /Justus Solid Cedar Homes/.test(bt), 'book.html includes the Justus/Friedenthal/Goitein story');
  check(/2827 30th Avenue W/.test(bt) && /Roberto Justus/.test(bt), 'book.html includes the 1950 census and Roberto Justus caveat');
  check(/Fredi \(Alfredo\) Schönberger/.test(bt) && /Eivor/.test(bt) && /Belém/.test(bt) && /Alfredo \(Alfred\) Schönberger/.test(bt), 'book.html includes the Fredi/Alfredo/Eivor Brazil account');
  check(/APESP|Delegacia/.test(bt) && /Sociedade Numismática/.test(bt) && /Klara Koller/.test(bt) && /Emeric/.test(bt), 'book.html includes APESP, SNB, Klara and Emeric');
  check(!/No record of Fredi has been found/.test(bt) && !/Who were Madeleine's other two siblings/.test(bt), 'book.html drops superseded Fredi statements');
  check(!/Krister|Curt Olof|Curt Olov|Suzanne Margareta|1957-10-29/.test(bt), 'book.html withholds Alfredo/Eivor living children details');
  check(/25 July 1953/.test(bt) && /Charles Tellier/.test(bt) && /12 July 2013/.test(bt) && /1004177-15\.2017\.8\.26\.0286/.test(bt), 'book.html includes the 1953 ICEM voyage and 12 July 2013 death');
  check(/0017693-56\.2001\.8\.14\.0301/.test(bt) && /Dina Claire/.test(bt) && /Largo do Paissandu/.test(bt) && /Artesanato Merk/.test(bt) && /Buchenwald-Wille/.test(bt) && /52484/.test(bt), 'book.html includes Eivor inventory, Brazil life and Buchenwald records');
  check(/31 January 1948/.test(bt) && /18 June 1948/.test(bt) && /6 March 1948/.test(bt) && /5 November 1953/.test(bt) && /15 February 1954/.test(bt) && /8621/.test(bt), 'book.html includes 1948 arrivals, Peter birth and 1953/54 naturalisation');
  check(/Katalin Braun/.test(bt) && /Braun Katalin/.test(bt) && !/Natália/.test(bt) && /alive in the 2000s/i.test(bt) === false, 'book.html includes Katalin Braun correction and drops stale phrases');
  check(/Florida/.test(bt) && /Marseille/.test(bt) && /3 April 1949/.test(bt) && /Vulcania/.test(bt) && /Eperjes/.test(bt) && /12611449/.test(bt), 'book.html includes S/S Florida, Vulcania homonym, Eperjes lead and YV 12611449');
  check(/entry 931/.test(bt) && /Berger Jani\/Hani/.test(bt) && /Magdolna/.test(bt) && /Templomtér 13/.test(bt) && /Wille/.test(bt) && /Ladislau Krausz/.test(bt) && /Satu Mare/.test(bt), 'book.html includes the browser re-pass register readings (entry 931, Krausz, Satu Mare)');
  check(/BH-F-00032-01509-00062/.test(bt) && /17492892/.test(bt) && /one woman/.test(bt) && /Saul Friedenthal/.test(bt) && /DE_1995025934/.test(bt) && /Sde Yehoshua/.test(bt), 'book.html includes 1920 register negative, YV 17492892, one woman, Saul Friedenthal, WA death certificate and Haifa burial');
  check(!/their records are not this family/.test(bt) && !/must not be confused with a different Jenő/.test(bt) && !/another Jenő Schönberger in Oradea/.test(bt) && !/entry 431/.test(bt) && !/Lajos Friedenthal/.test(bt) && !/Hani = Janka is not directly proved/.test(bt), 'book.html drops old other-Jenő/entry-431/Lajos/Hani-unproved statements');
  check(/Jack Wilfred Lipscombe/.test(bt) && /3 July 1914/.test(bt) && /26 December 1955/.test(bt) && /ED 40-59/.test(bt) && /no John Hancock child/i.test(bt), 'book.html includes Pass B Hancock/Lipscombe findings');
  check(/Rose Prumnicki/.test(bt) && /Rebecca Krasner/.test(bt) && /Workmen.s Circle/i.test(bt) && /Clover Hill/.test(bt) && /act 51/.test(bt) && /probable \(strong\)/.test(bt), 'book.html includes Pass B Morton findings');
  check(/Catherine Mackin his wife/.test(bt) && /Mrs\. Henry Nunnold, of Detroit/.test(bt) && /143rd Indiana/.test(bt) && /Fichier Origine/.test(bt) && /Arthur Tessier/.test(bt) && /Marie Sajot/.test(bt) && /Neuhornbach/.test(bt), 'book.html includes Pass B Boyer/Nunnold/deep-ancestry findings');
  check(!/said there were no other children/i.test(bt) && !/Charles and Sarah had only three children/i.test(bt) && !/The case is strong but not closed/.test(bt), 'book.html drops superseded Pass B statements');
  check(!/John Howard Lipscombe|Elizabeth Lipscombe Ritchie|Marianne Lipscombe/.test(bt), 'book.html withholds Jack Lipscombe living children');
  check(!/292-07-5631/.test(bt), 'book.html does not publish Paul Boyer SSN');
  check(/Sidney Archobold Hancock/.test(bt) && /household 53/.test(bt) && /514 Eighth Ave/.test(bt) && /25 June 1887/.test(bt) && /Martha Rantz/.test(bt), 'book.html includes C2 Hancock/Lipscombe/Steinbock findings');
  check(/Johannes Nunold/.test(bt) && /Anna Maria Dietrich/.test(bt) && /first cousins/.test(bt) && /2126594/.test(bt) && /2126816/.test(bt) && /Marsal Chrétien/.test(bt) && /3927 Drexel/.test(bt), 'book.html includes C2 Boyer/Nunnold/Wingen findings');
  check(/16215 Oxley/.test(bt) && /Fort Ord/.test(bt) && /Marian Morton Shapiro/.test(bt) && /Zion Memorial Park/.test(bt) && /364607642/.test(bt) && /10230 Dexter/.test(bt) && /9404 Oakland/.test(bt), 'book.html includes C2 Morton/Goldstein findings');
  check(!/still appears in no primary record/.test(bt) && !/Wingen acts were not viewed/.test(bt) && !/no record names Henry.s father/.test(bt), 'book.html drops superseded C2 statements');
  check(berr.length === 0, 'book.html has zero console/page errors');
  await bp.close();

  // Mobile smoke
  const mp = await browser.newPage({ viewport: { width: 390, height: 844 } });
  const merr = [];
  mp.on('pageerror', e => merr.push(e.message));
  mp.on('console', m => { if (m.type() === 'error') merr.push(m.text()); });
  await mp.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await mp.waitForTimeout(1500);
  const overflow = await mp.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  check(overflow <= 1, 'mobile has no horizontal overflow (' + overflow + ')');
  await mp.screenshot({ path: root + '/site/screenshots/final-m-tree.png' });
  await mp.close();

  check(errors.length === 0, 'desktop zero console/page errors: ' + JSON.stringify(errors.slice(0, 3)));
  check(failed.length === 0, 'desktop zero failed requests: ' + JSON.stringify(failed.slice(0, 3)));
  check(merr.length === 0, 'mobile zero console/page errors');
  console.log('EXTRA QA CHECKS:', total, 'FAILURES:', failures.length);
  if (failures.length) console.log(JSON.stringify(failures, null, 2));
  await browser.close();
  process.exit(failures.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
