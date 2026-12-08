<script setup>
import { computed, ref } from 'vue'

const props = defineProps({
  recipe: { type: Object, required: true },
  score: { type: Number, default: null },
  matched: { type: Array, default: () => [] },
  missing: { type: Array, default: () => [] },
})

const open = ref(false)
const spice = computed(() => '🌶'.repeat(props.recipe.spice_level))
const matchPct = computed(() => {
  const total = props.matched.length + props.missing.length
  return total ? Math.round((props.matched.length / total) * 100) : null
})
</script>

<template>
  <article class="card">
    <header>
      <h3>{{ recipe.name }}</h3>
      <span v-if="matchPct !== null" class="match">{{ matchPct }}% of ingredients</span>
    </header>
    <p class="meta">
      {{ recipe.region }} · {{ recipe.course }} · {{ recipe.prep_time_minutes }} min ·
      <span :title="`Spice level ${recipe.spice_level} of 3`">{{ spice }}</span>
      <span v-if="recipe.vegetarian"> · vegetarian</span>
    </p>
    <p class="desc">{{ recipe.description }}</p>

    <div v-if="matched.length" class="group">
      <strong>You have</strong>
      <ul class="tags have"><li v-for="i in matched" :key="i">{{ i }}</li></ul>
    </div>
    <div v-if="missing.length" class="group">
      <strong>You'll need</strong>
      <ul class="tags need"><li v-for="i in missing" :key="i">{{ i }}</li></ul>
    </div>

    <button class="toggle" type="button" :aria-expanded="open" @click="open = !open">
      {{ open ? 'Hide method' : 'Show method' }}
    </button>
    <ol v-if="open" class="steps">
      <li v-for="(step, n) in recipe.steps" :key="n">{{ step }}</li>
    </ol>
  </article>
</template>

<style scoped>
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 1.1rem 1.2rem;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}
header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 0.5rem;
}
h3 { margin: 0; font-size: 1.15rem; }
.match {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--accent);
  white-space: nowrap;
}
.meta { margin: 0; font-size: 0.85rem; color: var(--muted); text-transform: capitalize; }
.desc { margin: 0; }
.group strong { font-size: 0.8rem; color: var(--muted); }
.tags {
  list-style: none;
  margin: 0.25rem 0 0;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 0.3rem;
}
.tags li {
  font-size: 0.8rem;
  border-radius: 999px;
  padding: 0.1rem 0.6rem;
}
.have li { background: var(--accent-soft); color: var(--accent); }
.need li { background: var(--warn-soft); color: var(--warn); }
.toggle {
  align-self: start;
  margin-top: auto;
  background: none;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 0.3rem 0.8rem;
  color: var(--text);
}
.steps { margin: 0; padding-left: 1.2rem; font-size: 0.92rem; }
.steps li + li { margin-top: 0.3rem; }
</style>
