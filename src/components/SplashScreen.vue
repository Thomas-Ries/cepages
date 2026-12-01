<script setup>
import { ref, computed, onMounted } from "vue";
const emit = defineEmits(["fini"]);
const partant = ref(false);
const baies = computed(() => {
  const rangées = [[20,35,50,65,80],[27.5,42.5,57.5,72.5],[35,50,65],[42.5,57.5],[50]];
  const out = [];
  rangées.forEach((r, i) => r.forEach((x) => out.push({ x, y: 34 + i * 17, délai: 0.12 + out.length * 0.045 })));
  return out;
});
function passer() {
  if (partant.value) return;
  partant.value = true;
  setTimeout(() => emit("fini"), 450);
}
onMounted(() => setTimeout(passer, 2600));
</script>

<template>
  <div
    class="fixed inset-0 z-50 flex flex-col items-center justify-center bg-fond transition-opacity duration-500"
    :class="partant ? 'opacity-0 pointer-events-none' : 'opacity-100'"
    @click="passer"
  >
    <svg width="150" height="183" viewBox="0 0 100 122" class="mb-6">
      <path class="tige" d="M50 2 Q49 12 51 24" stroke="#6E675E" stroke-width="2.5" fill="none" />
      <ellipse class="feuille" cx="34" cy="12" rx="12" ry="5" fill="#8FA06B" />
      <circle
        v-for="(b, i) in baies" :key="i" class="baie"
        :cx="b.x" :cy="b.y" r="9"
        :style="{ animationDelay: b.délai + 's' }"
        fill="#C9CF92" stroke="#B4BC7E" stroke-width="1"
      />
    </svg>
    <h1 class="titre-anim text-3xl font-normal text-bordeaux">
      Cépages <span class="text-encre">&amp; arômes</span>
    </h1>
    <div class="filet-anim mt-4 h-px w-40 bg-bordeaux/60 origin-center" />
    <p class="mt-3 text-xs italic text-gris">touche pour entrer</p>
  </div>
</template>
