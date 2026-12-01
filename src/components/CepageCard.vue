<script setup>
import GrappeIcon from "./GrappeIcon.vue";
defineProps({ cepage: { type: Object, required: true } });
defineEmits(["ouvrir"]);
</script>

<template>
  <button
    class="flex w-full items-center gap-3 rounded-xl border border-ligne bg-carte px-4 py-3.5 text-left transition-colors active:border-bordeaux"
    @click="$emit('ouvrir', cepage)"
  >
    <GrappeIcon :couleur="cepage.couleur" :taille="36" />
    <div class="min-w-0 flex-1">
      <div class="text-[17px] leading-tight">
        {{ cepage.n }}
        <span v-if="cepage.maitrisé" class="ml-2 align-middle text-[9.5px] uppercase tracking-wider text-bordeaux">maîtrisé</span>
      </div>
      <div class="mt-1.5 text-[11.5px] italic text-gris">
        {{ cepage.lieux.split("·")[0].trim() }} · {{ cepage.zone }}
      </div>
      <div class="mt-1 flex items-center text-[10.5px] italic text-bordeaux">
        <span class="mr-1.5 inline-block h-[11px] w-[11px] rounded-full border border-black/25" :style="{ background: cepage.couleur }" />
        {{ cepage.robe }}
      </div>
    </div>
    <span
      class="shrink-0 rounded-xl px-2.5 py-1 text-[10px] uppercase tracking-wider"
      :class="cepage.fam === 'Rouge' ? 'bg-bordeaux text-white' : 'border border-gris text-gris'"
    >{{ cepage.fam }}</span>
  </button>
</template>
