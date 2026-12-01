<script setup>
import { computed } from "vue";
const props = defineProps({
  couleur: { type: String, required: true },
  taille: { type: [Number, String], default: 40 },
});
const baies = computed(() => {
  const rangées = [[20,35,50,65,80],[27.5,42.5,57.5,72.5],[35,50,65],[42.5,57.5],[50]];
  const out = [];
  rangées.forEach((r, i) => r.forEach((x) => out.push({ x, y: 34 + i * 17 })));
  return out;
});
</script>

<template>
  <svg :width="taille" :height="taille" viewBox="0 0 100 122" class="shrink-0">
    <path d="M50 2 Q49 12 51 24" stroke="#6E675E" stroke-width="2.5" fill="none" />
    <ellipse cx="34" cy="12" rx="12" ry="5" fill="#8FA06B" transform="rotate(-28 34 12)" />
    <circle
      v-for="(b, i) in baies" :key="i" :cx="b.x" :cy="b.y" r="9"
      :fill="couleur" stroke="rgba(0,0,0,.22)" stroke-width="1"
    />
    <circle cx="20" cy="34" r="3" fill="rgba(255,255,255,.35)" />
    <circle cx="35" cy="34" r="3" fill="rgba(255,255,255,.25)" />
  </svg>
</template>
