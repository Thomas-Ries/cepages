// état réactif global + persistance tolérante (localStorage peut être bloqué)
import { reactive, watch } from "vue";

function lire(cle, defaut) {
  try {
    const v = localStorage.getItem(cle);
    return v ? JSON.parse(v) : defaut;
  } catch (e) {
    return defaut;
  }
}
function ecrire(cle, val) {
  try { localStorage.setItem(cle, JSON.stringify(val)); } catch (e) { /* bac à sable */ }
}

export const etat = reactive({
  maitrise: new Set(lire("cepages-maitrise", [])),
  stats: lire("cepages-stats", { faits: 0, bons: 0, serie: 0, max: 0 }),
});

export function basculerMaitrise(nom) {
  if (etat.maitrise.has(nom)) etat.maitrise.delete(nom);
  else etat.maitrise.add(nom);
  ecrire("cepages-maitrise", [...etat.maitrise]);
}

export function enregistrerReponse(bon) {
  etat.stats.faits++;
  if (bon) {
    etat.stats.bons++;
    etat.stats.serie++;
    etat.stats.max = Math.max(etat.stats.max, etat.stats.serie);
  } else {
    etat.stats.serie = 0;
  }
  ecrire("cepages-stats", etat.stats);
}

export function normaliser(s) {
  return (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
}
