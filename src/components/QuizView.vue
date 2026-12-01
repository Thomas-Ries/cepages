<script setup>
import { ref, computed } from "vue";
import { CEPAGES } from "../data/cepages.js";
import { etat, enregistrerReponse } from "../store.js";

const LONGUEUR = 10;
const TYPES = [
  { lab: "Ce nez, quel cépage ?", champ: (c) => c.nezj + (c.neza ? " — avec l'âge : " + c.neza : "") },
  { lab: "Ce palais, quel cépage ?", champ: (c) => c.palais },
  { lab: "De quel cépage tient-on ce signalement ?", champ: (c) => c.aveugle },
  { lab: "Quel cépage pour cet accord ?", champ: (c) => c.accord },
];

const quiz = ref([]);
const qi = ref(0);
const qBons = ref(0);
const choisi = ref(null);
const fini = ref(false);

function melange(a) {
  const t = a.slice();
  for (let i = t.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [t[i], t[j]] = [t[j], t[i]];
  }
  return t;
}

function nouvelleSession() {
  quiz.value = melange(CEPS_AFFICHÉS()).slice(0, LONGUEUR).map((c) => {
    const ty = TYPES[Math.floor(Math.random() * TYPES.length)];
    const candidats = CEPAGES.filter((x) => x.n !== c.n && (Math.random() < 0.6 ? x.fam === c.fam : true));
    return { c, ty, opts: melange([c, ...melange(candidats).slice(0, 3)]) };
  });
  qi.value = 0;
  qBons.value = 0;
  choisi.value = null;
  fini.value = false;
}

// propriétés calculées
const q = computed(() => quiz.value[qi.value]);
const pc = computed(() => Math.round((qBons.value / LONGUEUR) * 100));

function répondre(opt) {
  if (choisi.value) return;
  choisi.value = opt.n;
  const bon = opt.n === q.value.c.n;
  if (bon) qBons.value++;
  enregistrerReponse(bon);
}

function suivant() {
  choisi.value = null;
  if (qi.value + 1 >= quiz.value.length) fini.value = true;
  else qi.value++;
}

// les cépages visibles dans la session (tous pour l'instant)
function CEPS_AFFICHÉS() { return CEPAGES; }
</script>

<template>
  <div class="mx-auto max-w-[760px] px-4 pb-24 pt-3">
    <!-- écran de fin -->
    <div v-if="fini" class="pt-6 text-center">
      <div class="text-[11px] font-bold uppercase tracking-[2.5px] text-bordeaux">Session terminée</div>
      <h2 class="mt-2 text-[40px] font-normal text-encre">{{ qBons }} / {{ LONGUEUR }}</h2>
      <p class="mt-2 text-[12.5px] italic text-gris">
        {{ pc }} % —
        {{ pc >= 80 ? "palais affûté." : pc >= 50 ? "ça se muscle, continue." : "on garde les fiches sous la main et on recommence." }}
      </p>
      <button
        class="mx-auto mt-8 block rounded-lg bg-bordeaux px-6 py-3 text-[12px] uppercase tracking-[2px] text-white"
        @click="nouvelleSession()"
      >Nouvelle session</button>
    </div>

    <!-- question en cours -->
    <div v-else-if="q">
      <div class="px-1 pt-2">
        <div class="text-[11px] font-bold uppercase tracking-[2.5px] text-bordeaux">Entraînement</div>
        <h2 class="mt-1.5 text-[22px] font-normal">Question {{ qi + 1 }} / {{ quiz.length }}</h2>
        <p class="mt-1.5 text-[12.5px] italic text-gris">Trouve le cépage derrière le profil.</p>
      </div>

      <div class="mt-3 grid grid-cols-3 gap-2.5">
        <div class="rounded-xl border border-ligne bg-carte p-2.5 text-center">
          <div class="text-[20px] text-bordeaux">{{ etat.stats.bons }}</div>
          <div class="mt-1 text-[9px] uppercase tracking-wider text-gris">bons au total</div>
        </div>
        <div class="rounded-xl border border-ligne bg-carte p-2.5 text-center">
          <div class="text-[20px] text-bordeaux">{{ etat.stats.serie }}</div>
          <div class="mt-1 text-[9px] uppercase tracking-wider text-gris">série en cours</div>
        </div>
        <div class="rounded-xl border border-ligne bg-carte p-2.5 text-center">
          <div class="text-[20px] text-bordeaux">{{ etat.stats.max }}</div>
          <div class="mt-1 text-[9px] uppercase tracking-wider text-gris">meilleure série</div>
        </div>
      </div>

      <div class="mt-4 rounded-2xl border border-ligne bg-carte p-4">
        <div class="mb-2 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">{{ q.ty.lab }}</div>
        <p class="text-[15px] leading-relaxed">{{ q.ty.champ(q.c) }}</p>
      </div>

      <div class="mt-3">
        <button
          v-for="o in q.opts" :key="o.n"
          class="mb-2 block w-full rounded-xl border px-3.5 py-3 text-left text-[14.5px] transition-colors"
          :class="{
            'border-ligne bg-carte text-encre': !choisi,
            'border-ok bg-ok-bg text-ok': choisi && o.n === q.c.n,
            'border-[#B05A5A] text-[#B05A5A]': choisi && o.n !== q.c.n && choisi === o.n,
            'border-ligne bg-carte text-encre': choisi && o.n !== q.c.n && choisi !== o.n,
          }"
          @click="répondre(o)"
        >{{ o.n }}</button>
      </div>

      <div v-if="choisi" class="mt-2 rounded-xl border border-ligne p-4 text-[13.5px] leading-relaxed">
        <p>
          <template v-if="choisi === q.c.n"><span class="text-bordeaux">Exact.</span> </template>
          <template v-else><span class="text-bordeaux">C'était {{ q.c.n }}.</span> </template>
          <span class="text-bordeaux">À l'aveugle :</span> {{ q.c.aveugle }}
        </p>
        <p class="mt-2"><span class="text-bordeaux">À retenir :</span> {{ q.c.retenir }}</p>
      </div>

      <div v-if="choisi" class="mt-4 flex gap-2">
        <button class="flex-1 rounded-lg border border-ligne bg-carte px-3 py-3 text-[11.5px] uppercase tracking-[1.5px]" @click="nouvelleSession()">Arrêter</button>
        <button class="flex-1 rounded-lg bg-bordeaux px-3 py-3 text-[11.5px] uppercase tracking-[1.5px] text-white" @click="suivant()">
          {{ qi + 1 >= quiz.length ? "Terminer" : "Suivant" }}
        </button>
      </div>
    </div>

    <!-- premier écran -->
    <div v-else class="pt-6 text-center">
      <p class="mx-auto max-w-sm text-[13px] italic leading-relaxed text-gris">
        {{ LONGUEUR }} questions : retrouve le cépage derrière le nez, le palais, le signalement d'aveugle ou l'accord.
        Les pièges de tes fiches deviennent les distracteurs.
      </p>
      <button
        class="mx-auto mt-8 block rounded-lg bg-bordeaux px-8 py-3.5 text-[12px] uppercase tracking-[2px] text-white"
        @click="nouvelleSession()"
      >Commencer</button>
    </div>
  </div>
</template>
