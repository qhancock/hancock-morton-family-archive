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
  check(/PEOPLE\s+223/i.test(treeText), 'tree stats show 223 people');
  check(/SOURCES\s+220/i.test(treeText), 'tree stats show 220 sources');
  check(/PLACES\s+28/i.test(treeText), 'tree stats show 28 places');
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
  check(/Justus Solid Cedar Homes/.test(t) && /28 February 1936/.test(t), 'George drawer records 1995 obituary business titles and 1936 marriage date');
  check(/György Justus/.test(t) && /9 February 1913/.test(t), 'George drawer separates the same-name cousin György Justus');
  check(/entry no\. 94/.test(t) && /not the same man/.test(t), 'George drawer keeps entry 94 and cousin warning');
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
  check(/Lajos Friedenthal/.test(t) && /Róza Mandel/.test(t) && /Verona Goitein/.test(t), 'Rafael drawer names parents Lajos Friedenthal and Róza Mandel and wife Verona');
  check(/retired merchant/i.test(t) && /1913/.test(t), 'Rafael drawer records retired-merchant occupation');

  await page.goto('file:///' + root + '/site/index.html#person=J_Verona', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Hermann/.test(t) && /Sarolta Teller/.test(t), 'Verona drawer names parents Hermann Goitein and Sarolta Teller');
  check(/Adolf Rubin/.test(t) && /Rafael Friedenthal/.test(t), 'Verona drawer records both husbands Adolf Rubin and Rafael Friedenthal');
  check(/Adolfine/.test(t) && /Friderika/.test(t), 'Verona drawer names children Adolfine and Friderika');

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

  await page.goto('file:///' + root + '/site/index.html#person=J_Ferenc', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/19 March 1915/.test(t) && /Etelka Billitzer/.test(t) && /17 December 1940/.test(t), 'Ferenc drawer records 1915 birth and 1940 Budapest marriage');
  check(/DEGOB/.test(t) && /missing/i.test(t) && /survived/i.test(t), 'Ferenc drawer keeps labour-battalion “missing” vs DEGOB “survived” conflict');

  await page.goto('file:///' + root + '/site/index.html#person=J_Jozsef', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/10 February 1918/.test(t) && /pécsváradi országút 54/.test(t), 'József drawer records 1918 Pécs birth entry and address');
  check(/Haifa/.test(t) && /13 November 1938/.test(t), 'József drawer records 1938 Budapest marriage and 1976 Haifa death');

  await page.goto('file:///' + root + '/site/index.html#person=J_Janos', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/1 March 1920/.test(t) && /Pécs/.test(t) && /Brazil/.test(t), 'János drawer records 1920 Pécs birth and Brazil');
  check(/Roberto/.test(t) && /probable/i.test(t), 'János drawer names Roberto Justus link as probable');
  check(/10 June 2013/.test(t) && /Butantã/.test(t), 'János drawer records 2013 São Paulo death and Butantã burial');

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
  check(/not merged/.test(t) && /Sándor/.test(t), 'Salamon drawer keeps Sándor Jusztusz as an unmerged same-birth-date lead');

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
  check(/no Belém marriage record|No Belém marriage record/i.test(t), 'Fredi drawer notes Belém marriage/death records remain unfound');
  check(!/Krister|Curt Olof|Suzanne Margareta|1957-10-29/.test(t), 'Fredi drawer does not publish living children names or dates');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer-fredi.png' });
  const fFam = page.getByRole('button', { name: /^Family/ }).first();
  if (await fFam.count()) {
    await fFam.click(); await page.waitForTimeout(700);
    t = await page.locator('body').innerText();
    check(/Eivor Theresia Margareta Schönberger/.test(t) && /Klara Koller/.test(t) && /Emeric Schönberger/.test(t), 'Fredi Family tab lists Eivor, Klara and Emeric');
    check(/Jenő \(Eugen\) Schonberger/.test(t) && /Janka \(Johanna\) Schonberger/.test(t), 'Fredi Family tab lists parents Jenő and Janka');
  }

  await page.goto('file:///' + root + '/site/index.html#person=J_Eivor', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Eivor Theresia Margareta Schönberger/.test(t), 'Eivor drawer shows her name');
  check(/29 October 1929/.test(t) && /Stockholm/.test(t) && /20 March 2001/.test(t) && /Belém/.test(t), 'Eivor drawer records 1929 Stockholm birth and 2001 Belém death');
  check(/Rudolf Wilhelm Nilsson/.test(t) && /Sigrid Margareta Renström/.test(t), 'Eivor drawer names parents Rudolf Nilsson and Sigrid Margareta Renström');
  check(/Three children, born 1956–1959, living; details withheld/.test(t) && /Segerstedt/.test(t), 'Eivor drawer withholds children and cites Segerstedt');
  check(/Camexim/.test(t) && /63\.883\.748\/0001-08/.test(t) && /26\/01\/1996/.test(t) && /not a death record/i.test(t), 'Eivor drawer records Belém Camexim partnership and inapta caveat');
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
  check(/Jenő \(Eugen\) Schonberger/.test(t) && /Eugen Schonberger/.test(t) && /Hanna Berger/.test(t), 'Jenő drawer includes Eugen and APESP Eugen/Hanna forms');
  check(/Eugene, Johanna/.test(t) && /29 March 1914/.test(t) && /candidate/i.test(t), 'Jenő drawer carries Eugene/Johanna and 1914 candidate-only marriage index');
  check(/1891/.test(t) && /Hanni/.test(t), 'Jenő drawer keeps the 1891 namesake warning');
  await page.goto('file:///' + root + '/site/index.html#person=J_Janka', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Janka \(Johanna\) Schonberger/.test(t) && /Hanna Berger/.test(t) && /diminutive/i.test(t), 'Janka drawer explains Janka/Johanna/Hanna name forms');

  await page.goto('file:///' + root + '/site/index.html#person=J_Gabriella', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/18 April 1918/.test(t) && /Descoperă/.test(t) && /not been read/.test(t), 'Gabriella drawer carries 18 April 1918 index date with image-not-read caveat');
  check(/Yad Vashem/.test(t), 'Gabriella drawer keeps Yad Vashem year-only comparison');

  await page.goto('file:///' + root + '/site/index.html#person=J_Madeleine', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/2062279/.test(t) && /1961/.test(t) && /5349839/.test(t), 'Madeleine drawer adds 1961 São Paulo R.E. and Rio card indices');
  check(/Eugene, Johanna/.test(t) && /visit/i.test(t) && /interpretation remains open/i.test(t), 'Madeleine drawer marks 1961 Brazil visit as likely but open');

  // ---- New artifact viewers ----
  const artifactCases = [
    ['a_justus_1950_census', [/Justus, George R\./, /2827 30th Ave W/, /frozen foods/i, /Rengei, Hedwig/], '1950 Justus census household crop'],
    ['a_george_justus_obituary_1995', [/Justus Solid Cedar Homes/, /Feb\. 28, 1936/, /Federal Way/, /Hogyesz/], 'George R. Justus 1995 obituary clipping'],
    ['a_justus_birth_1913_entry94', [/Folyó szám \(entry no\.\): 94/, /György, fiú, izr\./, /bérkocsis/, /Friedenthal Friderika/], 'Hőgyész 1913 birth entry no. 94'],
    ['a_justus_marriage_1912_entry34', [/Folyó szám: 34/, /Jusztus Móricz/, /Guthmann Nina/, /Goitein Verona/, /Friedenthal Frida/], 'Hőgyész 1912 marriage entry no. 34'],
    ['a_jozsef_birth_1918_entry124', [/Folyó szám: 124/, /József, fiú, izr\./, /pécsváradi országút 54/, /27 February 1918/], 'Pécs 1918 birth entry no. 124'],
    ['a_rafael_friedenthal_death_1913', [/Folyó szám: 1028/, /Friedenthal Rafael/, /Friedenthal Lajos/, /Mandel Róza/, /77 éves/], 'Kecskemét 1913 Rafael Friedenthal death entry'],
    ['a_ferenc_etelka_marriage_1940', [/Folyószám: 1644/, /Billitzer Etelka/, /Friedenthal Frida/, /építési rajzoló/], 'Budapest 1940 Ferenc–Etelka marriage entry'],
    ['a_benedek_goitein_death_1921', [/Folyó szám: 1202/, /Goitein Benedek/, /Teller Sarolta/, /órasműves/], 'Budapest 1921 Benedek Goitein death entry'],
    ['a_ancestry_rio_alfredo_search', [/results for Alfredo Schonberger/, /Alfred Schönberger/, /Elvira Schenberger/, /1–5 of 5/, /4949749/], 'Ancestry Rio card search results (blurred index)'],
    ['a_descopera_jeno_marriage_index', [/Oradea - căsătoriți/, /BH-F-00032-01509-00033/, /Schonberger Jeno/, /29 March 1914/, /candidate/i, /bride is not shown/i], 'Descoperă Oradea marriage index for Jenő'],
    ['a_descopera_gabriella_birth_index', [/Oradea - născuți/, /BH-F-00032-01509-00060/, /Schonberger Gabriella/, /18 April 1918/, /not been viewed/i], 'Descoperă Oradea birth index for Gabriella'],
    ['a_apesp_delegacia_alfred_madeleine', [/Alfred Schonberger/, /3273460/, /Eugen Schonberger/, /Hanna Berger/, /1809431/, /406252/, /Madeleine Joan Schonberger Justus/, /2062279/, /not a screenshot/i, /Emissão R\.E\./], 'APESP Delegacia index rendered rows (Alfred + Madeleine)'],
    ['a_segerstedt_alfredo_eivor', [/Alfredo Schönberger/, /1920-03-31/, /Eivor Theresia Margareta/, /2001-03-20/, /Vigda 1953/, /name and year withheld/, /redacted/i], 'Segerstedt genealogy capture (children redacted)'],
    ['a_camexim_cnpj_alfred_eivor', [/CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA/, /63\.883\.748\/0001-08/, /ALFRED SCHONBERGER/, /EIVOR TERESIA MARGARETA SCHONBERGER/, /20\/11\/1991/, /26\/01\/1996/, /INAPTA/, /06\/11\/2018/, /not a death record/i], 'Camexim CNPJ rendered table (Alfred + Eivor, Belém)'],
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
  check(/Alfredo Schönberger marries Eivor Nilsson at Belém/.test(t), 'timeline contains the 1953 Belém marriage event');
  check(/São Paulo foreigner registration card \(R\.E\.\) issued to Alfred Schonberger/.test(t), 'timeline contains the 1953 APESP R.E. event');
  check(/Eivor Theresia Margareta Schönberger is said to have died at Belém/.test(t), 'timeline contains the 2001 Eivor death event');
  check(/“Alfredo Schonberger” publishes a numismatic article/.test(t), 'timeline contains the 2002 SNB article event');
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
  check(/28 February 1936/.test(t) && /family-supplied/i.test(t), 'story chapter 2 marks the 1936 marriage date family-supplied');
  check(/Madeleine Krausz/.test(t) && /5 July 1937/.test(t), 'story chapter 2 keeps the Krausz record and Marta’s 1937 birth');
  check(!/No record of Fredi/.test(t) && /Alfredo \(Alfred\) Schönberger/.test(t) && /Klara Koller/.test(t) && /Emeric/.test(t), 'story chapter 2 replaces the old Fredi claim with probable Alfredo, Klara and Emeric');
  check(/18 April 1918/.test(t) && /register image has not been read/.test(t), 'story chapter 2 carries the 18 April 1918 index date with caveat');

  await page.goto('file:///' + root + '/site/index.html#story/ch3', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Lajos Justus/.test(t) && /Friderica/.test(t) && /Harc/.test(t), 'story chapter 3 names Lajos and Friderica of Harc');
  check(/Blanka/.test(t) && /Sarolta Deutsch/.test(t) && /Paula Fürst/.test(t), 'story chapter 3 names Lajos’s sisters murdered at Auschwitz');
  check(/Erzsébet \(Beila\) Weiss/.test(t) && /4,790/.test(t), 'story chapter 3 records Beila Weiss and the 4,790 Tolna Jews');
  check(/Mor and Nina/.test(t), 'story chapter 3 explains the Mor-and-Nina corroboration');

  await page.goto('file:///' + root + '/site/index.html#story/ch4', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/entry no\. 94/.test(t) && /14 August 1913/.test(t), 'story chapter 4 carries George’s 1913 birth entry no. 94');
  check(/bérkocsis/.test(t) && /Jusztus Lajos/.test(t) && /Friedenthal Friderika/.test(t), 'story chapter 4 names Lajos the cabman and Friderika');
  check(/3 November 1912/.test(t) && /Goitein Verona/.test(t) && /Róza Mandel/.test(t), 'story chapter 4 carries the 1912 marriage and grandparents');
  check(/20 September 1889/.test(t) && /3 May 1889/.test(t) && /12 September/.test(t), 'story chapter 4 keeps Lajos and Friderica birth-date conflicts');
  check(/2827 30th Avenue W/.test(t) && /frozen-foods/.test(t), 'story chapter 4 carries the 1950 Seattle census and frozen foods');
  check(/Justus Solid Cedar Homes/.test(t) && /28 February 1936/.test(t), 'story chapter 4 carries 1995 obituary titles and 1936 date');
  check(/Roberto Justus/.test(t) && /probable/.test(t), 'story chapter 4 labels the Roberto Justus link probable');
  check(!/George is linked to them by convergence/.test(t), 'story chapter 4 drops the old convergence-only parentage claim');
  check(!/No passenger manifest has been found/.test(t), 'story chapter 4 drops the old “no passenger manifest” paragraph');
  check(!/a birth record would make it proof/.test(t), 'story chapter 4 drops the old “a birth record would make it proof” sentence');
  check(/Fredi/.test(t) && /Alfredo Schönberger/.test(t) && /31 March 1920/.test(t) && /Eivor Theresia Margareta Nilsson/.test(t), 'story chapter 4 carries Fredi/Alfredo, 31 March 1920 and Eivor');
  check(/Eugen Schonberger/.test(t) && /Hanna Berger/.test(t) && /Belém/.test(t) && /1953/.test(t), 'story chapter 4 carries APESP parents and the 1953 Belém marriage');
  check(/Eugene, Johanna/.test(t) && /1961/.test(t) && /Sociedade Numismática/.test(t) && /Chevra Kadisha/.test(t), 'story chapter 4 carries 1961 Brazil records, numismatics and cemetery negative');
  check(/probable, not proved/.test(t) && /three children born 1956–1959/.test(t), 'story chapter 4 labels identity probable-not-proved and withholds children details');
  check(!/Krister|Curt Olof|Suzanne Margareta|1957-10-29/.test(t), 'story chapter 4 does not name Alfredo/Eivor’s living children');
  await page.screenshot({ path: root + '/site/screenshots/final-story-ch4.png' });

  await page.goto('file:///' + root + '/site/index.html#story/ch5', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Goldie Jakubowitz Morton/.test(t) && /Częstochowa/.test(t), 'story chapter 5 carries the Goldstein/Jakubowitz narrative');
  check(/S\.S\. Finland/.test(t) && /Mordka/.test(t) && /Morton David Goldstein/.test(t), 'story chapter 5 carries 1921 arrival, Mordka and 1926 declaration');
  check(/16 August 1932/.test(t) && /Windsor/.test(t), 'story chapter 5 carries 1932 Windsor marriage');
  check(/first cousins/.test(t) && /medium-high/.test(t), 'story chapter 5 labels David-Goldie as probably first cousins');
  check(/unlinked leads only/.test(t) && /not as family members/.test(t), 'story chapter 5 keeps Holocaust candidates unlinked');

  await page.goto('file:///' + root + '/site/index.html#story/ch7', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /Mordechai David/.test(t) && /Windsor/.test(t), 'story chapter 7 names Riseberga, Mordechai David and Windsor');
  check(/Portland, Maine/.test(t) && /S\.S\. Finland/.test(t), 'story chapter 7 carries the Lipscombe and Goldstein crossings');
  check(/284 souls/.test(t) && /Kecskemét/.test(t) && /Goitein/.test(t), 'story chapter 7 carries Hőgyész 284 souls, Kecskemét and Goitein');
  check(/2827 30th Avenue W/.test(t) && /frozen-foods/.test(t), 'story chapter 7 carries the 1950 Seattle address and frozen foods');
  check(/Belém and São Paulo/.test(t) && /Eivor Nilsson at Belém in 1953/.test(t) && /1961/.test(t), 'story chapter 7 carries Belém, São Paulo and the 1961 visit');
  check(/Eugen Schonberger/.test(t) && /Hanna Berger/.test(t) && /three living children born 1956–1959/.test(t), 'story chapter 7 summarizes APESP parents and redacted children');

  await page.goto('file:///' + root + '/site/index.html#story/ch8', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/unlinked leads only/.test(t) && /DDSS/.test(t), 'story chapter 8 explains new sources and unlinked Holocaust leads');
  check(!/when David arrived and naturalized/.test(t), 'story chapter 8 drops the resolved arrival/naturalization question');
  check(/entry 94/.test(t) && /entry 34/.test(t), 'story chapter 8 explains the entry 94 / entry 34 correction');
  check(/9 February 1913/.test(t), 'story chapter 8 warns about the same-name cousin György Justus');
  check(!/When did the Justus family land in New York/.test(t), 'story chapter 8 drops the resolved Justus arrival question');
  check(/probable only/.test(t) && /manifest/.test(t), 'story chapter 8 keeps the 1948 manifest and Roberto link open questions');
  check(/What would prove it/.test(t) && /APESP R\.E\. card image for id 3273460/.test(t) && /Belém marriage record/.test(t), 'story chapter 8 names the proof documents for Fredi = Alfredo');
  check(/card images and register pages are unread/.test(t) && /indices, a Swedish family-tree page/.test(t), 'story chapter 8 distinguishes indices from unread images');
  check(/Klara Koller née Schönberger and Emeric Schönberger are named only/.test(t) && /Yizkor/.test(t), 'story chapter 8 narrows the sibling question to Klara/Emeric vs Yizkor');
  check(!/Who were Madeleine's other two siblings/.test(t) && !/Who were Madeleine’s other two siblings/.test(t), 'story chapter 8 drops the old unnamed-sibling question');
  check(/Alfred Schonberger \(id 3272994/.test(t) && /Novi Sad/.test(t) && /remain unlinked candidates/.test(t), 'story chapter 8 carries Fredi lookalike warnings and unlinked Yizkor Imre/Ella');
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
  check(/Belém/.test(t) && /Rio de Janeiro/.test(t), 'places view includes Belém and Rio de Janeiro');
  await page.screenshot({ path: root + '/site/screenshots/final-places.png' });

  await page.goto('file:///' + root + '/site/index.html#places/place=hovgyesz', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/284 souls/.test(t) && /Goitein/.test(t), 'Hőgyész place panel carries the 1929 community and rabbi Goitein');
  check(/entry no\. 94/.test(t) && /3 November 1912/.test(t), 'Hőgyész place panel carries entry 94 and the 1912 marriage');
  check(/Auschwitz/.test(t) && /Kaposvár/.test(t) && /4,790/.test(t), 'Hőgyész place panel carries the 1944 deportation and 4,790 figure');
  await page.screenshot({ path: root + '/site/screenshots/final-place-hogyesz.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  await page.goto('file:///' + root + '/site/index.html#places/place=belem', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Vigda 1953/.test(t) && /Eivor/.test(t) && /20 March 2001/.test(t) && /Guamá/.test(t), 'Belém place panel carries 1953 marriage, Eivor death and Jewish cemeteries');
  check(/Camexim/.test(t) && /inapta/i.test(t) && /not a death record/i.test(t), 'Belém place panel carries Camexim CNPJ and inapta-is-not-death caveat');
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
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);

  // Evidence panel counts
  await page.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  await page.locator('#evidenceOpen').click(); await page.waitForTimeout(900);
  t = await page.locator('body').innerText();
  check(/Sources/.test(t) && /\b220\b/.test(t), 'Sources panel shows 220 sources');
  check(/APESP Delegacia index/.test(t) && /Segerstedt genealogy/.test(t), 'Sources panel lists new Fredi/APESP/Segerstedt sources');
  check(/X155/.test(t) || /Same-name public traces in Brazil/.test(t), 'Sources panel includes the last new Fredi source');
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
  check(!/Krister|Curt Olof|Suzanne Margareta|1957-10-29/.test(bt), 'book.html withholds Alfredo/Eivor living children details');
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
