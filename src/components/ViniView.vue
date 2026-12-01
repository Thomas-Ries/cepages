<script setup>
import { ref } from "vue";
import { VINIFICATION } from "../data/vinification.js";

const ouverte = ref(null);
</script>

<template>
  <div class="mx-auto max-w-[760px] px-4 pb-24 pt-3">
    <div class="px-1 pt-2">
      <div class="text-[11px] font-bold uppercase tracking-[2.5px] text-bordeaux">École du contenant</div>
      <h2 class="mt-1.5 text-[22px] font-normal">Vinification &amp; élevage</h2>
      <p class="mt-1.5 text-[12.5px] italic leading-normal text-gris">
        Huit fiches mémo : ce que chaque contenant fait au vin, et comment le reconnaître au verre.
      </p>
    </div>

    <div class="mt-5 space-y-2.5">
      <button
        v-for="v in VINIFICATION" :key="v.n"
        class="flex w-full items-center justify-between gap-3 rounded-xl border border-ligne bg-carte px-4 py-3.5 text-left transition-colors active:border-bordeaux"
        @click="ouverte = v"
      >
        <div class="min-w-0">
          <div class="text-[16px]">{{ v.n }}</div>
          <div class="mt-1.5 text-[11.5px] italic text-gris">{{ v.vol }}</div>
        </div>
        <span class="shrink-0 rounded-xl border border-gris px-2.5 py-1 text-[10px] uppercase tracking-wider text-gris">fiche</span>
      </button>
    </div>

    <div class="mt-5 rounded-xl border border-bordeaux bg-bordeaux-bg p-4">
      <h3 class="mb-2 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Pourquoi ça compte</h3>
      <p class="text-[14px] italic leading-relaxed text-bordeaux">
        Identifier un élevage, c'est une question d'aveugle classique : vanille et café sur un fruit net = fûts neufs ;
        fruit pur et droit = inox ; rondeur sans arôme de bois = béton, grand fût ou amphore.
      </p>
    </div>
  </div>

  <div v-if="ouverte" class="fixed inset-0 z-40 overflow-y-auto bg-fond">
    <div class="sticky top-0 bg-fond px-[18px] pb-3 pt-5 border-b border-ligne">
      <button class="mb-2 text-[13px] tracking-wide text-bordeaux" @click="ouverte = null">&larr; Retour</button>
      <h2 class="text-[28px] font-normal leading-tight">{{ ouverte.n }}</h2>
      <div class="mt-1 text-[12.5px] italic text-bordeaux">{{ ouverte.vol }}</div>
    </div>
    <div class="px-[18px] pb-12 pt-4">
      <section class="my-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Ce que c'est</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ ouverte.quoi }}</p>
      </section>
      <section class="my-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Ce qu'il donne au vin</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ ouverte.effets }}</p>
      </section>
      <div class="my-5 rounded-xl border border-ligne bg-carte p-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">À l'aveugle</h3>
        <p class="text-[14px] leading-relaxed">{{ ouverte.aveugle }}</p>
      </div>
      <section class="my-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Où le rencontrer</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ ouverte.ou }}</p>
      </section>
      <div class="my-5 rounded-xl border border-bordeaux bg-bordeaux-bg p-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">À retenir</h3>
        <p class="text-[15px] italic leading-relaxed text-bordeaux">{{ ouverte.retenir }}</p>
      </div>
    </div>
  </div>
</template>
