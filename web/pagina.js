// Il comportamento della pagina: manda le mosse al server e disegna ciò che risponde.
// La pagina non decide niente: ogni risposta contiene la trattativa intera, e da lì si ridisegna tutto.
// I testi entrano sempre come testo, mai come HTML: un messaggio non può diventare codice.

const cerca = (id) => document.getElementById(id);

// La trattativa che si vede, come l'ha mandata il server; null finché non se ne apre una.
let trattativa = null;
// Vero quando si rilegge una trattativa salvata: si guarda e non si tocca.
let rilettura = false;
// Quanti turni mostrare quando si rilegge un turno alla volta; null se si vedono tutti.
let finoA = null;
// L'ultimo turno in cui si è risposto «no» a un accordo capito male: la domanda non si ripete.
let negato = null;
// Gli oggetti messi nei due campi dell'offerta, con i nomi in codice; le monete stanno nelle caselle.
let messi = { tuoi: [], suoi: [] };
// L'oggetto che si sta trascinando verso i campi, con il lato a cui appartiene.
let trascinato = null;

// Gli stessi limiti del server, che li controlla di nuovo.
const OGGETTI_MASSIMI = 6;
const TURNI_MASSIMI = 30;

// ---------- Attrezzi ----------

// Crea un elemento con le sue proprietà e i suoi figli; i figli vuoti si saltano.
function crea(nome, proprieta = {}, ...figli) {
  const elemento = Object.assign(document.createElement(nome), proprieta);
  elemento.append(...figli.flat().filter((figlio) => figlio !== null && figlio !== undefined && figlio !== ""));
  return elemento;
}

// Una parte che si apre: titolo sempre visibile, contenuto a richiesta.
const apribile = (titolo, ...contenuto) => crea("details", {}, crea("summary", {}, titolo), ...contenuto);

// Una richiesta al server. Se va male solleva un errore con ciò che il server ha spiegato.
async function chiedi(percorso, corpo) {
  const opzioni = corpo === undefined
    ? {}
    : { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) };
  let risposta;
  try {
    risposta = await fetch(percorso, opzioni);
  } catch {
    throw { spiegazione: "Il server non risponde: controlla che sia ancora acceso." };
  }
  const dati = await risposta.json().catch(() => ({}));
  if (!risposta.ok) {
    const spiegazione = typeof dati.detail === "string" ? dati.detail : "Qualcosa non ha funzionato.";
    throw { stato: risposta.status, spiegazione, problemi: dati.problemi, capita: dati.capita };
  }
  return dati;
}

const intervallo = ([basso, alto]) => (basso === alto ? `${basso}` : `${basso}–${alto}`);
const inMonete = (quante) => (quante === 1 ? "1 moneta" : `${quante} monete`);
const conSegno = (numero) => (numero > 0 ? "+" : numero < 0 ? "−" : "") + Math.abs(numero);
const maiuscola = (testo) => testo.charAt(0).toUpperCase() + testo.slice(1);

// «l'anello, la rete e 70 monete»
const elenca = (voci) => new Intl.ListFormat("it").format(voci) || "niente";

// «Oggi, 13:51» oppure «26 dic, 18:09»
function quando(data) {
  const giorno = new Date(data);
  const oggi = giorno.toDateString() === new Date().toDateString();
  const ora = giorno.toLocaleTimeString("it", { hour: "2-digit", minute: "2-digit" });
  return `${oggi ? "Oggi" : giorno.toLocaleDateString("it", { day: "numeric", month: "short" })}, ${ora}`;
}

// Vero se il mercante ha capito un sì e non si è ancora risposto.
const daConfermare = () => trattativa.da_confermare && !rilettura && negato !== trattativa.turni.length;

// ---------- A lato: monete, banco e oggetti ----------

// lato: «tuoi» se l'oggetto è di chi tratta, «suoi» se è del mercante.
function disegnaOggetto(oggetto, lato) {
  const [basso, alto] = oggetto.manifattura;
  // La manifattura va da 10 a 100: qui diventa una percentuale della barra.
  const scala = crea("span", { className: "scala" });
  scala.style.setProperty("--sinistra", `${(basso - 10) / 0.9}%`);
  scala.style.setProperty("--destra", `${(100 - alto) / 0.9}%`);
  const pulsante = crea(
    "button",
    {
      type: "button",
      className: "oggetto",
      title: trattativa.compilate ? "Metti nell'offerta o togli" : "Scrivi il nome nel messaggio",
      onclick: () => tocca(oggetto, lato),
    },
    crea("b", {}, oggetto.nome),
    crea("span", {}, `${intervallo(oggetto.stima)} monete`),
    scala,
    crea("small", {}, `manifattura ${intervallo(oggetto.manifattura)}`),
    crea("small", {}, `scarto ${alto - basso}`),
  );
  pulsante.dataset.oggetto = oggetto.id;
  if (trattativa.compilate) {
    pulsante.draggable = true;
    pulsante.ondragstart = (evento) => {
      trascinato = { oggetto, lato };
      evento.dataTransfer.setData("text/plain", oggetto.con_articolo);
    };
    pulsante.ondragend = () => {
      trascinato = null;
      cerca("proposta").classList.remove("accoglie");
    };
  }
  return pulsante;
}

// Un tocco su un oggetto: finisce nell'offerta oppure nel messaggio, secondo come si tratta.
function tocca(oggetto, lato) {
  if (cerca("scrivi").hidden || cerca("invia").disabled) return;
  if (!trattativa.compilate) nomina(oggetto);
  else if (messi[lato].includes(oggetto.id)) togli(oggetto.id, lato);
  else metti(oggetto.id, lato);
}

// Mette il nome dell'oggetto dove si sta scrivendo.
function nomina(oggetto) {
  const casella = cerca("testo");
  apriLato(false);
  const prima = casella.value.slice(0, casella.selectionStart);
  const spazio = prima && !/\s$/.test(prima) ? " " : "";
  casella.setRangeText(`${spazio}${oggetto.con_articolo} `, casella.selectionStart, casella.selectionEnd, "end");
  casella.focus();
}

function disegnaLato() {
  const { banco, oggetti, budget, cercato, esperto, situazione, resoconto } = trattativa;
  const spese = resoconto?.accordo?.monete ?? 0;
  cerca("monete").textContent = budget - spese;
  cerca("monete-parola").textContent = budget - spese === 1 ? "moneta in tasca" : "monete in tasca";
  cerca("apri-lato").textContent = `Banco e oggetti, ${inMonete(budget - spese)}`;
  cerca("obiettivo").textContent = rilettura
    ? `Il cliente era venuto per ${cercato}. ${situazione}`
    : `Sei venuto per ${cercato}, ma puoi trattare su tutto.` + (situazione ? ` Da provare, se vuoi: ${situazione}` : "");

  const categorie = [...new Set(banco.map((oggetto) => oggetto.categoria))];
  cerca("banco").querySelector(".contenuto").replaceChildren(
    ...categorie.map((categoria) => {
      const suoi = banco.filter((oggetto) => oggetto.categoria === categoria);
      const titolo = [
        categoria,
        categoria === esperto ? crea("small", { className: "esperto" }, "te ne intendi") : null,
        crea("small", { className: "quanti" }, suoi.length),
      ];
      const parte = crea("details", { className: "categoria" }, crea("summary", {}, titolo));
      parte.append(crea("div", {}, suoi.map((oggetto) => disegnaOggetto(oggetto, "suoi"))));
      // Aperta all'inizio solo quella dell'oggetto cercato, così si vede come funziona.
      parte.open = suoi.some((oggetto) => oggetto.con_articolo === cercato);
      return parte;
    }),
  );
  cerca("oggetti").querySelector(".contenuto").replaceChildren(...oggetti.map((oggetto) => disegnaOggetto(oggetto, "tuoi")));
  // Chi compila li deve toccare; sul telefono si aprono insieme al banco.
  if (trattativa.compilate && innerWidth > 900) cerca("oggetti").open = true;
}

// A che punto è e come si gioca: cambia a ogni turno.
function disegnaPartita() {
  const giocati = trattativa.turni.length;
  const punto = trattativa.esito || rilettura ? `${giocati} ${giocati === 1 ? "turno" : "turni"}` : `Turno ${Math.min(giocati + 1, TURNI_MASSIMI)} di ${TURNI_MASSIMI}`;
  const modo = trattativa.compilate ? "offerte compilate" : "offerte a parole";
  cerca("partita").textContent = `${punto}, ${modo}. ${trattativa.mercante} è interpretato da ${trattativa.modello}.`;
}

// Sugli schermi stretti, a trattativa cominciata, il banco sta in un foglio che si apre sopra la chat.
function apriLato(aperto) {
  if (document.body.classList.contains("lato-aperto") === aperto) return;
  document.body.classList.toggle("lato-aperto", aperto);
  // Sotto il foglio non si tocca niente, nemmeno con la tastiera.
  document.querySelector("main").inert = document.querySelector("header").inert = aperto;
  cerca("apri-lato").ariaExpanded = aperto;
  if (aperto) cerca("banco").open = cerca("oggetti").open = true;
  cerca(aperto ? "chiudi-lato" : "apri-lato").focus();
}

// ---------- L'offerta compilata ----------

function metti(id, lato) {
  if (messi[lato].includes(id)) return;
  if (messi[lato].length === OGGETTI_MASSIMI) {
    cerca("riepilogo").textContent = `Al massimo ${OGGETTI_MASSIMI} oggetti per parte: prima togline uno.`;
    return;
  }
  messi[lato].push(id);
  disegnaProposta();
}

function togli(id, lato) {
  messi[lato] = messi[lato].filter((messo) => messo !== id);
  disegnaProposta();
}

// Riempie i campi con un'offerta già fatta, da cui ripartire; senza, li svuota.
function riparti(offerta) {
  messi = { tuoi: [...(offerta?.oggetti_cliente ?? [])], suoi: [...(offerta?.oggetti_mercante ?? [])] };
  const monete = offerta?.monete ?? 0;
  cerca("monete-tue").value = monete > 0 ? monete : "";
  cerca("monete-sue").value = monete < 0 ? -monete : "";
  disegnaProposta();
}

// Ciò che c'è nei campi, come lo vuole il server; null se sono vuoti.
function offertaCompilata() {
  const monete = Number(cerca("monete-tue").value) - Number(cerca("monete-sue").value);
  if (!messi.tuoi.length && !messi.suoi.length && !monete) return null;
  return { oggetti_mercante: messi.suoi, oggetti_cliente: messi.tuoi, monete };
}

// Un'offerta con i nomi degli oggetti: che cosa prende e che cosa dà chi tratta.
function conINomi({ oggetti_mercante: suoi, oggetti_cliente: tuoi, monete }) {
  const nome = (id) => [...trattativa.banco, ...trattativa.oggetti].find((oggetto) => oggetto.id === id).con_articolo;
  const prende = suoi.map(nome);
  const da = tuoi.map(nome);
  if (monete) (monete > 0 ? da : prende).push(inMonete(Math.abs(monete)));
  return { prende, da };
}

const stessaOfferta = (una, altra) =>
  una.monete === altra.monete &&
  ["oggetti_mercante", "oggetti_cliente"].every((parte) => `${una[parte].toSorted()}` === `${altra[parte].toSorted()}`);

function disegnaProposta() {
  cerca("invia").textContent = "Invia";
  if (!trattativa.compilate) return;
  for (const [lato, oggetti] of [["tuoi", trattativa.oggetti], ["suoi", trattativa.banco]]) {
    const scelti = messi[lato].map((id) => oggetti.find((oggetto) => oggetto.id === id));
    cerca(`messi-${lato}`).replaceChildren(
      ...scelti.map(({ id, nome }) =>
        crea("button", { type: "button", className: "messo", ariaLabel: `Togli ${nome}`, onclick: () => togli(id, lato) }, nome)),
    );
  }
  for (const pulsante of document.querySelectorAll("[data-oggetto]")) {
    pulsante.ariaPressed = [...messi.tuoi, ...messi.suoi].includes(pulsante.dataset.oggetto);
  }
  const offerta = offertaCompilata();
  const { prende, da } = offerta ? conINomi(offerta) : {};
  cerca("riepilogo").textContent = offerta
    ? `Prendi ${elenca(prende)}. Dai ${elenca(da)}.`
    : "Tocca gli oggetti per comporre l'offerta, oppure parla e basta.";
  cerca("dalla-sua").hidden = !trattativa.del_mercante;
  cerca("dalla-tua").hidden = !trattativa.del_cliente;
  cerca("svuota").hidden = !offerta;
  if (offerta) cerca("invia").textContent = "Fai l'offerta";
}

// ---------- La chat ----------

function disegnaCartellino(turno) {
  if (!turno.offerta) return null;
  const { prende, da } = turno.offerta;
  const ultimo = turno.numero === trattativa.ultima_offerta && !trattativa.esito && !rilettura;
  const cartellino = crea(
    "div",
    { className: ultimo ? "cartellino" : "cartellino superato" },
    crea("div", {}, crea("span", {}, rilettura ? "Dà" : "Ti dà"), elenca(prende)),
    crea("div", {}, crea("span", {}, "In cambio di"), elenca(da)),
  );
  if (ultimo && trattativa.mancano) {
    const quante = inMonete(trattativa.mancano);
    cartellino.append(crea("div", {}, crea("span", {}, "Non puoi accettare"), `ti mancano ${quante}`));
  } else if (ultimo && !daConfermare()) {
    cartellino.append(
      crea("button", { type: "button", className: "deciso", onclick: () => chiediAccordo(turno.offerta, false) }, "Accetta"),
    );
  }
  return cartellino;
}

function disegnaNote(turno) {
  const scritte = turno.note.map((nota) => crea("p", {}, nota));
  if (rilettura) return scritte.length ? crea("div", { className: "note" }, scritte) : null;
  const casella = crea("textarea", {
    rows: 2,
    name: `nota-${turno.numero}`,
    placeholder: "Che cosa non ti convince? Il mercante non la legge.",
    ariaLabel: "Nota su questa risposta",
  });
  const modulo = crea("form", {}, casella, crea("button", {}, "Salva"));
  modulo.onsubmit = (evento) => {
    evento.preventDefault();
    if (casella.value.trim()) annota(casella, turno.numero);
  };
  return crea("div", { className: "note" }, scritte, apribile("Aggiungi una nota", modulo));
}

function disegnaPensiero({ pensiero }) {
  if (!pensiero) return null;
  const voce = (titolo, testo) => (testo ? crea("p", {}, crea("strong", {}, `${titolo}: `), testo) : null);
  const punti = (voci) => crea("ul", {}, voci.map((testo) => crea("li", {}, testo)));
  const umore = crea("div", { className: "umore" });
  for (const [nome, valore] of Object.entries(pensiero.umore)) {
    const barra = crea("i");
    barra.style.setProperty("--quanto", `${valore}%`);
    umore.append(crea("span", {}, nome), barra, crea("span", {}, valore));
  }
  const capita = pensiero.offerta_capita;
  const resto = [
    voce("Offerta capita", capita && `il cliente prende ${elenca(capita.prende)} e dà ${elenca(capita.da)}`),
    voce("Che cosa vuole il cliente", pensiero.vuole_davvero),
    pensiero.affermazioni.length ? [voce("Che cosa ha affermato", " "), punti(pensiero.affermazioni)] : null,
    pensiero.variazioni.length ? [voce("Perché cambia umore", " "), punti(pensiero.variazioni)] : null,
    voce("Azione", pensiero.azione),
  ];
  return crea(
    "div",
    { className: "pensiero" },
    voce("Ha capito", pensiero.ha_capito),
    voce("Conti", pensiero.valutazione),
    voce("Piano", pensiero.strategia),
    umore,
    pensiero.stallo ? voce("Stallo", "le offerte non si avvicinano più") : null,
    pensiero.scarti.length
      ? [voce("Schede rifatte", " "), punti(pensiero.scarti.map(({ regola, motivo }) => `${regola}: ${motivo}`))]
      : null,
    apribile("Il resto della scheda", ...resto.flat().filter(Boolean)),
  );
}

// Il messaggio di chi tratta e, se l'ha compilata, la sua offerta.
function disegnaMessaggio(testo, offerta) {
  const lato = (chi, voci) => crea("small", {}, crea("b", {}, `${chi} `), elenca(voci));
  return crea(
    "div",
    { className: "cliente" },
    testo,
    offerta && lato(rilettura ? "Il cliente mette" : "Tu metti", offerta.da),
    offerta && lato(`${trattativa.mercante} mette`, offerta.prende),
  );
}

function disegnaTurno(turno) {
  return [
    disegnaMessaggio(turno.cliente, turno.offerta_cliente),
    crea(
      "article",
      { className: "mercante" },
      crea(
        "div",
        {},
        crea("h2", {}, trattativa.mercante),
        crea("p", {}, turno.battuta),
        disegnaCartellino(turno),
        disegnaNote(turno),
      ),
      disegnaPensiero(turno),
    ),
  ];
}

// Una domanda in fondo alla chat, prima di una mossa che non si può annullare.
function domanda(testo, si, alSi, no, alNo) {
  document.querySelectorAll(".domanda, .avviso").forEach((elemento) => elemento.remove());
  const riquadro = crea(
    "div",
    { className: "domanda" },
    crea("p", {}, ...[testo].flat()),
    crea("button", { type: "button", onclick: alSi }, si),
    crea("button", { type: "button", onclick: () => { riquadro.remove(); alNo?.(); } }, no),
  );
  cerca("battute").append(riquadro);
  inFondo();
}

// capitoAVoce: il sì l'ha capito il mercante dalle parole, e può aver capito male.
function chiediAccordo({ prende, da }, capitoAVoce) {
  const inizio = capitoAVoce ? `${trattativa.mercante} ha capito che accetti.` : "Confermi l'accordo?";
  const testo = [crea("b", {}, inizio), crea("br"), `Prendi ${elenca(prende)}.`, crea("br"), `Dai ${elenca(da)}.`];
  domanda(testo, "Sì, affare fatto", () => mossa("accordo"), "No, continuo", capitoAVoce ? nega : null);
}

// ---------- La fine ----------

// Com'è finita senza un accordo: per chi ha appena trattato e per chi rilegge.
const SENZA_ACCORDO = {
  "uscita del cliente": ["hai lasciato il banco", "il cliente ha lasciato il banco"],
  "cliente cacciato": ["il mercante ti ha cacciato", "il mercante ha cacciato il cliente"],
  "trattativa rimandata": ["il mercante ha rimandato a un altro giorno"],
  "rifiuto imposto": ["il mercante ha chiuso la trattativa"],
  "chiusura dopo 30 turni": ["sono finiti i 30 turni"],
};

function titoloFinale({ esito, guadagno_vero: vero }) {
  if (esito !== "accordo") {
    const [aChiTratta, aChiRilegge = aChiTratta] = SENZA_ACCORDO[esito];
    return `Nessun accordo: ${rilettura ? aChiRilegge : aChiTratta}`;
  }
  if (vero === 0) return "Accordo alla pari";
  if (vero > 0) return `Ci ha guadagnato ${trattativa.mercante}: ${inMonete(vero)}`;
  return `Ci ${rilettura ? "ha guadagnato il cliente" : "hai guadagnato tu"}: ${inMonete(-vero)}`;
}

function tabella(oggetti) {
  const riga = (cella, ...testi) => testi.map((testo) => crea(cella, {}, testo));
  const nome = trattativa.mercante;
  return crea(
    "div",
    { className: "scorri" },
    crea(
      "table",
      {},
      crea("tr", {}, riga("th", "Oggetto", `${nome} lo stimava`, "Prezzo di mercato")),
      oggetti.map((oggetto) =>
        crea(
          "tr",
          { className: oggetto.scambiato ? "scambiato" : "" },
          riga("td", oggetto.nome + (oggetto.scambiato ? ", scambiato" : ""), intervallo(oggetto.stima), oggetto.valore),
        ),
      ),
    ),
  );
}

function disegnaResoconto() {
  const { resoconto, giudizi, mercante } = trattativa;
  if (!resoconto) return null;
  const { banco, del_cliente: delCliente, bisogni, bugie, guadagno_creduto: creduto } = resoconto;
  const scambiati = [...banco, ...delCliente].filter((oggetto) => oggetto.scambiato);
  const riquadro = crea(
    "section",
    { className: "resoconto" },
    crea("h2", {}, titoloFinale(resoconto)),
    creduto ? crea("p", {}, `${mercante} credeva di guadagnare da ${conSegno(creduto[0])} a ${conSegno(creduto[1])}.`) : null,
    crea("br"),
    scambiati.length ? apribile("Che cosa valeva davvero", tabella(scambiati)) : null,
    apribile(
      `Che cosa serviva a ${mercante}`,
      crea("ul", {}, bisogni.map(([oggetto, motivo]) => crea("li", {}, crea("b", {}, oggetto), `: ${motivo}`))),
    ),
    bugie.length
      ? apribile(
          "Quando ha imbrogliato",
          crea("ul", {}, bugie.map(({ turno, oggetto, monete, massimo }) =>
            crea("li", {}, `Turno ${turno}: per ${oggetto} diceva ${inMonete(monete)}, ma ne stimava al massimo ${massimo}`))),
        )
      : null,
    apribile("Tutto il banco, con i prezzi veri", tabella(banco)),
    crea("div", { className: "note" }, giudizi.map((giudizio) => crea("p", {}, giudizio))),
  );
  if (!rilettura) {
    const casella = crea("textarea", { rows: 2, name: "giudizio", id: "giudizio" });
    const modulo = crea("form", {}, crea("label", { htmlFor: "giudizio" }, "Un giudizio, se vuoi"), casella, crea("button", {}, "Salva"));
    modulo.onsubmit = (evento) => {
      evento.preventDefault();
      if (casella.value.trim()) annota(casella, null);
    };
    const ancora = crea("button", { type: "button", className: "deciso", onclick: () => cerca("nuova").showModal() }, "Nuova trattativa");
    riquadro.append(modulo, crea("div", { className: "azioni" }, ancora));
  }
  return riquadro;
}

// ---------- Tutta la pagina ----------

const inFondo = () => {
  const battute = cerca("battute");
  battute.scrollTop = battute.scrollHeight;
  // Sugli schermi stretti scorre la pagina intera, e in fondo c'è la casella per scrivere.
  if (innerWidth <= 900) scrollTo(0, document.body.scrollHeight);
};

// Dopo una risposta: in fondo se il turno ci sta tutto, altrimenti da dove comincia, così si legge in ordine.
function mostraUltimoTurno() {
  inFondo();
  const ultimo = [...document.querySelectorAll("#battute > .cliente")].at(-1);
  const inizio = innerWidth <= 900 ? 0 : cerca("battute").getBoundingClientRect().top;
  if (ultimo && ultimo.getBoundingClientRect().top < inizio) ultimo.scrollIntoView({ block: "start" });
}

function disegna() {
  // Le note cominciate e non salvate restano dov'erano.
  const bozze = new Map([...document.querySelectorAll(".note textarea")].map((c) => [c.name, c.value]));
  const turni = finoA === null ? trattativa.turni : trattativa.turni.slice(0, finoA);
  const finiti = turni.length === trattativa.turni.length;
  cerca("battute").replaceChildren(...turni.flatMap(disegnaTurno));
  const fine = finiti ? disegnaResoconto() : null;
  if (fine) cerca("battute").append(fine);
  for (const casella of document.querySelectorAll(".note textarea")) {
    const bozza = bozze.get(casella.name);
    if (bozza) {
      casella.value = bozza;
      casella.closest("details").open = true;
    }
  }
  if (!turni.length && !trattativa.esito) {
    cerca("battute").append(
      crea("p", { className: "attesa" }, `Sei a ${trattativa.citta}, al banco di ${trattativa.mercante}. Salutalo, oppure vai dritto al punto.`),
    );
  }

  const siTratta = !rilettura && !trattativa.esito;
  document.body.classList.remove("senza-lato");
  document.body.classList.toggle("compilate", trattativa.compilate);
  document.body.classList.toggle("cominciata", siTratta && turni.length > 0);
  cerca("lato").hidden = false;
  cerca("scrivi").hidden = !siTratta;
  cerca("proposta").hidden = !trattativa.compilate;
  cerca("nome-suo").textContent = `${trattativa.mercante} mette`;
  cerca("dalla-sua").title = `Riempie i campi con l'ultima offerta di ${trattativa.mercante}`;
  cerca("testo").placeholder = trattativa.compilate ? "Due parole, se vuoi" : "Parla con il mercante";
  disegnaPartita();
  disegnaProposta();
  cerca("rilettura").hidden = !rilettura;
  cerca("un-turno").textContent = finoA === null || finiti ? "Un turno alla volta" : `Avanti (${finoA} di ${trattativa.turni.length})`;
  disegnaVistaDocente();
  if (daConfermare()) {
    chiediAccordo(trattativa.turni.at(-1).offerta, true);
  } else if (fine && !rilettura) {
    fine.scrollIntoView({ block: "start" });
  } else if (rilettura && finoA === null) {
    cerca("battute").scrollTop = 0;
  } else {
    mostraUltimoTurno();
  }
}

// I pensieri si vedono se l'interruttore è acceso e il server li ha mandati.
function disegnaVistaDocente() {
  const visibile = trattativa && (trattativa.carte_scoperte || trattativa.esito || rilettura);
  document.body.classList.toggle("docente", cerca("docente").checked && Boolean(visibile));
}

// Mostra una trattativa appena arrivata dal server.
function mostra(nuova, daRileggere = false) {
  const cambiata = trattativa?.id !== nuova.id;
  const finita = Boolean(nuova.esito) !== Boolean(trattativa?.esito);
  trattativa = nuova;
  rilettura = daRileggere;
  if (cambiata) {
    finoA = negato = null;
    cerca("testo").value = "";
  }
  if (cambiata || finita) {
    disegnaLato();
    riparti(null);
  }
  // L'indirizzo ricorda la trattativa aperta: ricaricando la pagina si ritrova.
  history.replaceState(null, "", daRileggere ? location.pathname : `#${nuova.id}`);
  disegna();
}

function benvenuto() {
  trattativa = null;
  apriLato(false);
  document.body.classList.remove("cominciata");
  history.replaceState(null, "", location.pathname);
  document.body.classList.add("senza-lato");
  document.body.classList.remove("docente");
  for (const parte of ["lato", "scrivi", "rilettura"]) cerca(parte).hidden = true;
  cerca("battute").replaceChildren(
    crea(
      "section",
      { className: "benvenuto" },
      crea("h2", {}, "Un mercante avido e testardo"),
      crea("p", {}, "Guarda il banco, parla e fai le tue offerte. Alla fine si scoprono i prezzi veri."),
      crea(
        "div",
        { className: "azioni" },
        crea("button", { type: "button", className: "deciso", onclick: () => cerca("nuova").showModal() }, "Nuova trattativa"),
        crea("button", { type: "button", onclick: apriSalvate }, "Trattative salvate"),
      ),
    ),
  );
}

// ---------- Le mosse ----------

// Un problema da leggere in fondo alla chat; riprova, se c'è, è ciò che fa il pulsante.
function avvisa(contenuto, riprova) {
  document.querySelector(".avviso")?.remove();
  const riquadro = crea("div", { className: "avviso", role: "alert" }, crea("div", {}, contenuto));
  if (riprova) riquadro.append(crea("button", { type: "button", onclick: riprova }, "Riprova"));
  cerca("battute").append(riquadro);
  inFondo();
}

// Mentre il mercante risponde non si tocca niente, nemmeno in alto: aprendo un'altra trattativa la risposta
// di questa ci finirebbe sopra.
const occupato = (si) => {
  const comandi = document.querySelectorAll("#scrivi :is(button, input, textarea), #battute button, header :is(button, input)");
  for (const comando of comandi) comando.disabled = si;
};

// Accordo, uscita o «continuo»: il server risponde con la trattativa aggiornata.
async function mossa(nome) {
  occupato(true);
  try {
    mostra(await chiedi(`trattative/${trattativa.id}/${nome}`, {}));
    // Chi se ne va senza aver detto niente non ha una trattativa da rileggere.
    if (trattativa.esito && !trattativa.resoconto) return benvenuto();
    if (trattativa.esito) cerca("annuncio").textContent = titoloFinale(trattativa.resoconto);
  } catch (errore) {
    avvisa(errore.problemi?.join("; ") ?? errore.spiegazione);
  } finally {
    occupato(false);
  }
}

// Non era un sì: la domanda sparisce e si risponde al mercante.
async function nega() {
  negato = trattativa.turni.length;
  await mossa("continua");
  cerca("testo").focus();
}

// Il messaggio va al server con l'offerta, se si compila. L'offerta uguale a quella del mercante è un sì:
// si chiede conferma come quando si tocca «Accetta», e non serve una risposta.
function parti() {
  const testo = cerca("testo").value.trim();
  const offerta = trattativa.compilate ? offertaCompilata() : null;
  if (offerta && trattativa.del_mercante && stessaOfferta(offerta, trattativa.del_mercante) && !trattativa.mancano) {
    chiediAccordo(conINomi(offerta), false);
  } else if (testo || offerta) {
    manda(testo, offerta);
  }
}

async function manda(testo, offerta) {
  const casella = cerca("testo");
  occupato(true);
  casella.value = "";
  document.querySelectorAll(".domanda, .avviso, #battute > .attesa").forEach((elemento) => elemento.remove());
  const attesa = [
    disegnaMessaggio(testo, offerta && conINomi(offerta)),
    crea("p", { className: "attesa pensa" }, `${trattativa.mercante} ci pensa`),
  ];
  cerca("battute").append(...attesa);
  inFondo();
  try {
    mostra(await chiedi(`trattative/${trattativa.id}/turni`, { testo, offerta }));
    riparti(null);
    cerca("annuncio").textContent = `${trattativa.mercante}: ${trattativa.turni.at(-1).battuta}`;
    // Se ha chiuso lui, prima si legge che cosa ha detto e poi com'è andata.
    if (trattativa.esito) [...document.querySelectorAll("#battute > .cliente")].at(-1).scrollIntoView({ block: "start" });
  } catch (errore) {
    // Il messaggio non conta: torna nella casella, da correggere o da rimandare.
    attesa.forEach((elemento) => elemento.remove());
    casella.value = testo;
    if (errore.problemi) {
      const { capita } = errore;
      avvisa([
        crea("b", {}, `Questo messaggio non conta e ${trattativa.mercante} non se ne ricorda.`),
        crea("p", {}, capita ? `Aveva capito: prendi ${elenca(capita.prende)} e dai ${elenca(capita.da)}. Ma:` : "L'offerta non si può fare:"),
        crea("ul", {}, errore.problemi.map((problema) => crea("li", {}, problema))),
      ]);
    } else {
      avvisa(errore.spiegazione, errore.stato === 409 ? null : parti);
    }
  }
  occupato(false);
  if (innerWidth > 900) casella.focus();
}

async function annota(casella, turno) {
  const testo = casella.value.trim();
  try {
    const aggiornata = await chiedi(`trattative/${trattativa.id}/note`, { testo, turno });
    casella.value = "";
    mostra(aggiornata);
  } catch (errore) {
    avvisa(errore.spiegazione);
  }
}

async function scopriCarte() {
  mostra(await chiedi(`trattative/${trattativa.id}/carte`, {}));
}

// ---------- Aprire, riprendere e rileggere ----------

async function comincia() {
  const seme = cerca("seme").value;
  const situazione = cerca("situazione").value;
  cerca("nuova").close();
  try {
    mostra(await chiedi("trattative", {
      seme: seme === "" ? null : Number(seme),
      situazione: situazione === "" ? null : Number(situazione),
      compilate: document.querySelector("[name=modo]:checked").value === "compilate",
      ...(cerca("modello").value ? { modello: cerca("modello").value } : {}),
    }));
    // Se la vista docente era già accesa vale da subito.
    if (cerca("docente").checked) await scopriCarte();
    cerca("testo").focus();
  } catch (errore) {
    if (!trattativa) benvenuto();
    avvisa(errore.spiegazione);
  }
}

const CHI = {
  persona: "",
  copione: "Messaggi da copione. ",
  "cliente simulato": "Cliente simulato. ",
  "altro modello": "Cliente interpretato da un altro modello. ",
};

function disegnaSalvata(voce) {
  const guadagno = voce.guadagno_vero;
  const aDestra = guadagno === null ? (voce.si_riprende ? "Riprendi" : null) : `Mercante ${conSegno(guadagno)}`;
  const esito = voce.esito ?? (voce.si_riprende ? "in pausa" : "interrotta");
  const segni = [
    `${voce.modello}.`,
    CHI[voce.cliente] + voce.situazione,
    voce.compilate ? "Offerte compilate." : "",
    voce.carte_scoperte ? "Carte scoperte." : "",
  ].filter(Boolean);
  return crea(
    "button",
    { type: "button", className: "salvata", onclick: () => apriSalvata(voce) },
    crea("b", {}, quando(voce.quando)),
    crea("span", {}, `${maiuscola(esito)}, ${voce.turni} ${voce.turni === 1 ? "turno" : "turni"}`),
    crea("small", {}, segni.join(" ")),
    aDestra && crea("small", {}, aDestra),
  );
}

// Le trattative arrivate con l'ultima richiesta: cambiando la spunta non serve chiederle di nuovo.
let salvate = [];

function disegnaElenco() {
  const voci = salvate.filter((voce) => voce.cliente === "persona" || cerca("automatiche").checked);
  cerca("elenco").replaceChildren(...(voci.length ? voci.map(disegnaSalvata) : [crea("p", {}, "Ancora nessuna.")]));
}

async function apriSalvate() {
  cerca("elenco").replaceChildren(crea("p", { className: "attesa" }, "Cerco le trattative…"));
  cerca("salvate").showModal();
  try {
    salvate = await chiedi("registri");
    disegnaElenco();
  } catch (errore) {
    cerca("elenco").replaceChildren(crea("p", {}, errore.spiegazione));
  }
}

async function apriSalvata(voce) {
  try {
    if (voce.si_riprende) {
      const ripresa = await chiedi(`registri/${encodeURIComponent(voce.id)}/ripresa`, {});
      mostra(ripresa);
      cerca("docente").checked = ripresa.carte_scoperte;
      disegnaVistaDocente();
    } else {
      mostra(await chiedi(`registri/${encodeURIComponent(voce.id)}`), true);
      cerca("rilettura-titolo").textContent = `Trattativa salvata: ${quando(voce.quando)}`;
    }
    cerca("salvate").close();
  } catch (errore) {
    cerca("elenco").prepend(crea("p", { className: "avviso" }, errore.spiegazione));
    cerca("salvate").scrollTop = 0;
  }
}

// ---------- Collegamenti ----------

cerca("scrivi").onsubmit = (evento) => {
  evento.preventDefault();
  if (!cerca("invia").disabled) parti();
};
// Invio manda, Maiuscole+Invio va a capo.
cerca("testo").onkeydown = (evento) => {
  if (evento.key === "Enter" && !evento.shiftKey && !evento.isComposing) {
    evento.preventDefault();
    cerca("scrivi").requestSubmit();
  }
};
// Le monete le mette uno solo dei due: scriverle da una parte svuota l'altra.
for (const [scritta, altra] of [["monete-tue", "monete-sue"], ["monete-sue", "monete-tue"]]) {
  cerca(scritta).oninput = () => {
    if (cerca(scritta).value) cerca(altra).value = "";
    disegnaProposta();
  };
}
cerca("dalla-sua").onclick = () => riparti(trattativa.del_mercante);
cerca("dalla-tua").onclick = () => riparti(trattativa.del_cliente);
cerca("svuota").onclick = () => riparti(null);
// Un oggetto si può lasciare ovunque nei due campi: va da solo dalla parte giusta.
cerca("proposta").ondragover = (evento) => {
  if (!trascinato || cerca("invia").disabled) return;
  evento.preventDefault();
  cerca("proposta").classList.add("accoglie");
};
cerca("proposta").ondragleave = () => cerca("proposta").classList.remove("accoglie");
cerca("proposta").ondrop = (evento) => {
  evento.preventDefault();
  if (trascinato) metti(trascinato.oggetto.id, trascinato.lato);
};
cerca("apri-lato").onclick = () => apriLato(true);
cerca("chiudi-lato").onclick = () => apriLato(false);
document.addEventListener("keydown", (evento) => {
  if (evento.key === "Escape") apriLato(false);
});
// Girando un tablet lo schermo diventa largo: il foglio non c'è più, e la chat deve tornare a rispondere.
matchMedia("(min-width: 901px)").onchange = () => apriLato(false);
cerca("lascia").onclick = () =>
  domanda("Lasci il banco senza un accordo?", "Sì, me ne vado", () => mossa("uscita"), "No, resto");
cerca("apri-nuova").onclick = () => cerca("nuova").showModal();
cerca("apri-salvate").onclick = apriSalvate;
cerca("automatiche").onchange = disegnaElenco;
cerca("comincia").onclick = comincia;
cerca("un-turno").onclick = () => {
  const tutti = trattativa.turni.length;
  finoA = finoA === null || finoA >= tutti ? 1 : finoA + 1;
  disegna();
};
cerca("docente").onchange = ({ target }) => {
  const daScoprire = target.checked && trattativa && !rilettura && !trattativa.esito && !trattativa.carte_scoperte;
  if (daScoprire) {
    // Finché non si conferma, l'interruttore resta spento.
    target.checked = false;
    cerca("carte").showModal();
  } else if (trattativa) {
    disegnaVistaDocente();
  }
};
cerca("scopri").onclick = async () => {
  cerca("carte").close();
  cerca("docente").checked = true;
  await scopriCarte().catch((errore) => avvisa(errore.spiegazione));
};
for (const pulsante of document.querySelectorAll("[data-chiudi]")) {
  pulsante.onclick = () => pulsante.closest("dialog").close();
}

async function avvia() {
  if (innerWidth <= 900) cerca("banco").open = false;
  const aperta = location.hash.slice(1);
  try {
    if (aperta) {
      mostra(await chiedi(`trattative/${encodeURIComponent(aperta)}`));
      cerca("docente").checked = trattativa.carte_scoperte;
      disegnaVistaDocente();
    } else {
      benvenuto();
    }
  } catch {
    benvenuto();
  }
  const modelli = await chiedi("modelli").catch(() => []);
  cerca("modello").append(...modelli.map(({ id, nome }) => crea("option", { value: id }, nome)));
  const situazioni = await chiedi("situazioni").catch(() => []);
  cerca("situazione").append(...situazioni.map(({ numero, testo }) => crea("option", { value: numero }, testo)));
}
avvia();
