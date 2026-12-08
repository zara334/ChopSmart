<script setup>
import { onMounted, ref } from 'vue'
import IngredientForm from '../components/IngredientForm.vue'
import RecipeCard from '../components/RecipeCard.vue'

const suggestions = ref([])
const results = ref(null)
const loading = ref(false)
const error = ref('')

onMounted(async () => {
  try {
    const res = await fetch('/api/ingredients')
    if (res.ok) suggestions.value = await res.json()
  } catch {
    // Autocomplete is optional; the form still works without it.
  }
})

async function recommend(payload) {
  loading.value = true
  error.value = ''
  try {
    const res = await fetch('/api/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })
    if (!res.ok) throw new Error(`Server responded ${res.status}`)
    results.value = (await res.json()).results
  } catch (e) {
    error.value = `Couldn't reach the ChopSmart API. Is the backend running on port 8000? (${e.message})`
    results.value = null
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <IngredientForm :suggestions="suggestions" :loading="loading" @submit="recommend" />

  <p v-if="error" class="error" role="alert">{{ error }}</p>

  <section v-if="results" class="results" aria-live="polite">
    <h2>{{ results.length ? 'Recommended for you' : 'No matches yet' }}</h2>
    <p v-if="!results.length" class="empty">
      Try adding more ingredients or loosening the filters.
    </p>
    <div class="grid">
      <RecipeCard
        v-for="r in results"
        :key="r.recipe.id"
        :recipe="r.recipe"
        :score="r.score"
        :matched="r.matched"
        :missing="r.missing"
      />
    </div>
  </section>
</template>

<style scoped>
.error {
  margin-top: 1rem;
  padding: 0.75rem 1rem;
  border-radius: 10px;
  background: #fdecec;
  color: #9b1c1c;
}
.results h2 { margin: 2rem 0 0.75rem; font-size: 1.3rem; }
.empty { color: var(--muted); }
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 1rem;
}
</style>
