<script setup>
import { ref, computed } from "vue";
import { CEPAGES } from "./data/cepages.js";
import { etat, normaliser } from "./store.js";
import SplashScreen from "./components/SplashScreen.vue";
import CepageCard from "./components/CepageCard.vue";
import CepageDetail from "./components/CepageDetail.vue";
import QuizView from "./components/QuizView.vue";
import ViniView from "./components/ViniView.vue";

const splash = ref(true);
const onglet = ref("cep");
const recherche = ref("");
const fFam = ref("");
const fZone = ref("");
const ficheOuverte = ref(null);

const résultats = computed(() => {
  const q = normaliser(recherche.value.trim());
  return CEPAGES.filter((c) => {
    if (fFam.value && c.fam !== fFam.value) return false;
    if (fZone.value && c.zone !== fZone.value) return false;
    if (!q) return true;
    const sac = normaliser([
      c.n, c.fam, c.zone, c.lieux, c.nezj, c.neza, c.palais, c.accord, c.aveugle, c.retenir,
      c.visages.map((v) => v[0] + " " + v[1]).join(" "),
    ].join(" "));
    return sac.includes(q);
  });
});

const familles = [
  { val: "", lab: "Tous" },
  { val: "Blanc", lab: "Blancs" },
  { val: "Rouge", lab: "Rouges" },
];
const zones = [
  { val: "", lab: "France & monde" },
  { val: "France", lab: "France" },
  { val: "Monde", lab: "Monde" },
];

const sousTitres = {
  cep: "25 fiches, les repères d'aveugle et les arômes",
  quiz: "Dix questions pour affûter ton palais",
  vini: "Contenants, volumes, effets sur le vin",
};

function changerOnglet(k) {
  onglet.value = k;
  window.scrollTo({ top: 0 });
}
</script>

<template>
  <SplashScreen v-if="splash" @fini="splash = false" />

  <!-- entête -->
  <header class="sticky top-0 z-10 border-b border-ligne bg-fond px-[18px] pb-3 pt-[22px]">
    <div class="mx-auto max-w-[760px]">
      <div class="text-[11px] font-bold uppercase tracking-[2.5px] text-bordeaux">Mémo &amp; entraînement</div>
      <h1 class="text-[26px] font-normal">Cépages <span class="text-bordeaux">&amp; arômes</span></h1>
      <div class="mt-0.5 text-[12px] italic text-gris">{{ sousTitres[onglet] }}</div>

      <div v-if="onglet === 'cep'" class="mt-3 flex gap-2">
        <input
          v-model="recherche"
          type="search"
          placeholder="Cépage, région, arôme, accord..."
          class="w-full flex-1 rounded-[10px] border border-ligne bg-carte px-3.5 py-[11px] text-[15px] outline-none focus:border-bordeaux"
        />
      </div>

      <div v-if="onglet === 'cep'" class="mt-2.5 flex flex-wrap gap-[7px]">
        <button
          v-for="f in familles" :key="'f' + f.val"
          class="rounded-full px-3.5 py-[7px] text-[12.5px]"
          :class="fFam === f.val ? 'border border-bordeaux bg-bordeaux-bg text-bordeaux' : 'border border-ligne bg-carte text-encre'"
          @click="fFam = f.val"
        >{{ f.lab }}</button>
        <span class="w-1.5" />
        <button
          v-for="z in zones" :key="'z' + z.val"
          class="rounded-full px-3.5 py-[7px] text-[12.5px]"
          :class="fZone === z.val ? 'border border-bordeaux bg-bordeaux-bg text-bordeaux' : 'border border-ligne bg-carte text-encre'"
          @click="fZone = z.val"
        >{{ z.lab }}</button>
      </div>
    </div>
  </header>

  <!-- onglets -->
  <main>
    <div v-if="onglet === 'cep'" class="mx-auto max-w-[760px] px-4 pb-24 pt-3">
      <div class="px-1 text-[11.5px] italic text-gris">
        {{ résultats.length }} {{ résultats.length === 1 ? "cépage" : "cépages" }}
        <template v-if="recherche.trim()"> pour « {{ recherche.trim() }} »</template>
      </div>
      <div class="mt-2.5 space-y-2.5 md:grid md:grid-cols-2 md:gap-2.5 md:space-y-0">
        <CepageCard
          v-for="c in résultats" :key="c.n"
          :cepage="{ ...c, maitrisé: etat.maitrise.has(c.n) }"
          @ouvrir="ficheOuverte = $event"
        />
      </div>
      <p v-if="!résultats.length" class="px-1 pt-6 text-[13px] italic text-gris">Aucun cépage ne correspond.</p>
    </div>

    <QuizView v-else-if="onglet === 'quiz'" />
    <ViniView v-else />
  </main>

  <!-- barre d'onglets -->
  <nav class="fixed bottom-0 left-0 right-0 z-20 flex border-t border-ligne bg-carte px-2 pb-[calc(10px+env(safe-area-inset-bottom))] pt-2.5">
    <button
      class="flex-1 py-1.5 text-[11px] uppercase tracking-[2px]"
      :class="onglet === 'cep' ? 'text-bordeaux' : 'text-gris'"
      @click="changerOnglet('cep')"
    >Cépages</button>
    <button
      class="flex-1 py-1.5 text-[11px] uppercase tracking-[2px]"
      :class="onglet === 'quiz' ? 'text-bordeaux' : 'text-gris'"
      @click="changerOnglet('quiz')"
    >Entraînement</button>
    <button
      class="flex-1 py-1.5 text-[11px] uppercase tracking-[2px]"
      :class="onglet === 'vini' ? 'text-bordeaux' : 'text-gris'"
      @click="changerOnglet('vini')"
    >Vinification</button>
  </nav>

  <CepageDetail v-if="ficheOuverte" :cepage="ficheOuverte" @fermer="ficheOuverte = null" />
</template>
