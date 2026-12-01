<script setup>
import { computed } from "vue";
import GrappeIcon from "./GrappeIcon.vue";
import { etat, basculerMaitrise } from "../store.js";

const props = defineProps({ cepage: { type: Object, required: true } });
defineEmits(["fermer"]);

const maitrisé = computed(() => etat.maitrise.has(props.cepage.n));
</script>

<template>
  <div class="fixed inset-0 z-40 overflow-y-auto bg-fond">
    <div class="sticky top-0 bg-fond px-[18px] pb-3 pt-5 border-b border-ligne">
      <button class="mb-2 text-[13px] tracking-wide text-bordeaux" @click="$emit('fermer')">&larr; Retour</button>
      <div class="flex items-center gap-3.5">
        <GrappeIcon :couleur="cepage.couleur" :taille="74" />
        <div>
          <h2 class="text-[28px] font-normal leading-tight">{{ cepage.n }}</h2>
          <div class="mt-1 text-[12.5px] italic text-bordeaux">{{ cepage.robe }}</div>
          <span
            class="mt-2 inline-block rounded-xl px-2.5 py-1 text-[10px] uppercase tracking-wider"
            :class="cepage.fam === 'Rouge' ? 'bg-bordeaux text-white' : 'border border-gris text-gris'"
          >{{ cepage.fam }}</span>
        </div>
      </div>
      <div class="mt-3.5 border-t border-ligne pt-2 text-[12.5px] italic text-gris">{{ cepage.lieux }}</div>
    </div>

    <div class="px-[18px] pb-12 pt-3">
      <div class="my-4 grid grid-cols-2 gap-2.5">
        <div v-for="s in cepage.specs" :key="s[0]"
             class="rounded-lg border border-ligne border-l-[3px] border-l-bordeaux bg-carte px-3 py-2.5">
          <div class="mb-1 text-[10px] font-bold uppercase tracking-wider text-bordeaux">{{ s[0] }}</div>
          <div class="text-[13px]">{{ s[1] }}</div>
        </div>
      </div>

      <section class="my-5">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Nez jeune</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ cepage.nezj }}</p>
      </section>
      <section class="my-5">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Nez avec l'âge</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ cepage.neza }}</p>
      </section>
      <section class="my-5">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Palais</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ cepage.palais }}</p>
      </section>
      <section class="my-5">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Ses visages</h3>
        <ul>
          <li v-for="(v, i) in cepage.visages" :key="i" class="border-b border-dotted border-ligne py-2.5 text-[14px] leading-snug">
            <span class="text-bordeaux">{{ v[0] }}</span> — <span class="italic text-gris">{{ v[1] }}</span>
          </li>
        </ul>
      </section>

      <div class="my-5 rounded-xl border border-ligne bg-carte p-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">À l'aveugle</h3>
        <p class="text-[14px] leading-relaxed">{{ cepage.aveugle }}</p>
      </div>

      <section class="my-5">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">Accord</h3>
        <p class="text-[14.5px] leading-[1.7]">{{ cepage.accord }}</p>
      </section>

      <div class="my-5 rounded-xl border border-bordeaux bg-bordeaux-bg p-4">
        <h3 class="mb-2.5 text-[11px] font-bold uppercase tracking-[2px] text-bordeaux">À retenir</h3>
        <p class="text-[15px] italic leading-relaxed text-bordeaux">{{ cepage.retenir }}</p>
      </div>

      <button
        class="mt-4 w-full rounded-lg border px-3 py-3 text-[12px] uppercase tracking-[2px]"
        :class="maitrisé ? 'border-ligne text-gris' : 'border-bordeaux text-bordeaux'"
        @click="basculerMaitrise(cepage.n)"
      >{{ maitrisé ? "Cépage maîtrisé" : "Je maîtrise ce cépage" }}</button>
    </div>
  </div>
</template>
