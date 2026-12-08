<script setup>
import { ref } from 'vue'

defineProps({
  suggestions: { type: Array, default: () => [] },
  loading: { type: Boolean, default: false },
})
const emit = defineEmits(['submit'])

const ingredients = ref([])
const draft = ref('')
const region = ref('')
const course = ref('')
const vegetarian = ref(false)
const maxTime = ref('')

function addIngredient() {
  const value = draft.value.trim().toLowerCase()
  if (value && !ingredients.value.includes(value)) ingredients.value.push(value)
  draft.value = ''
}

function removeIngredient(item) {
  ingredients.value = ingredients.value.filter((i) => i !== item)
}

function onKeydown(e) {
  if (e.key === 'Enter' || e.key === ',') {
    e.preventDefault()
    addIngredient()
  } else if (e.key === 'Backspace' && !draft.value && ingredients.value.length) {
    ingredients.value.pop()
  }
}

function submit() {
  if (draft.value.trim()) addIngredient()
  if (!ingredients.value.length) return
  emit('submit', {
    ingredients: ingredients.value,
    region: region.value || null,
    course: course.value || null,
    vegetarian: vegetarian.value,
    max_time: maxTime.value ? Number(maxTime.value) : null,
    limit: 6,
  })
}
</script>

<template>
  <form class="form" @submit.prevent="submit">
    <label for="ingredient-input" class="label">Your ingredients</label>
    <div class="chips">
      <span v-for="item in ingredients" :key="item" class="chip">
        {{ item }}
        <button type="button" :aria-label="`Remove ${item}`" @click="removeIngredient(item)">×</button>
      </span>
      <input
        id="ingredient-input"
        v-model="draft"
        list="ingredient-suggestions"
        placeholder="e.g. rice, tomato, onion — press Enter to add"
        autocomplete="off"
        @keydown="onKeydown"
      />
      <datalist id="ingredient-suggestions">
        <option v-for="s in suggestions" :key="s" :value="s" />
      </datalist>
    </div>

    <div class="filters">
      <label>
        Region
        <select v-model="region">
          <option value="">Any</option>
          <option>Nationwide</option>
          <option>North</option>
          <option>South-West</option>
          <option>South-East</option>
          <option>South-South</option>
        </select>
      </label>
      <label>
        Course
        <select v-model="course">
          <option value="">Any</option>
          <option value="main">Main</option>
          <option value="soup">Soup</option>
          <option value="side">Side</option>
          <option value="snack">Snack</option>
          <option value="breakfast">Breakfast</option>
        </select>
      </label>
      <label>
        Max time (min)
        <input v-model="maxTime" type="number" min="5" step="5" placeholder="Any" />
      </label>
      <label class="check">
        <input v-model="vegetarian" type="checkbox" />
        Vegetarian
      </label>
    </div>

    <button class="submit" type="submit" :disabled="loading || (!ingredients.length && !draft.trim())">
      {{ loading ? 'Finding recipes…' : 'Suggest recipes' }}
    </button>
  </form>
</template>

<style scoped>
.form {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 1.25rem;
  display: grid;
  gap: 1rem;
}
.label { font-weight: 600; }
.chips {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  align-items: center;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 0.4rem;
}
.chips input {
  border: none;
  flex: 1;
  min-width: 14rem;
}
.chips input:focus-visible { outline: none; }
.chips:focus-within { outline: 2px solid var(--accent); outline-offset: 2px; }
.chip {
  background: var(--accent-soft);
  color: var(--accent);
  border-radius: 999px;
  padding: 0.2rem 0.4rem 0.2rem 0.7rem;
  display: inline-flex;
  align-items: center;
  gap: 0.2rem;
  font-size: 0.9rem;
}
.chip button {
  border: none;
  background: none;
  color: inherit;
  font-size: 1.1rem;
  line-height: 1;
  padding: 0 0.25rem;
}
.filters {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}
.filters label {
  display: grid;
  gap: 0.25rem;
  font-size: 0.9rem;
  color: var(--muted);
}
.filters input[type='number'] { width: 8rem; }
.filters .check {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  align-self: end;
  padding-bottom: 0.5rem;
}
.submit {
  justify-self: start;
  background: var(--accent);
  color: #fff;
  border: none;
  border-radius: 10px;
  padding: 0.65rem 1.4rem;
  font-weight: 600;
}
.submit:disabled { opacity: 0.55; cursor: not-allowed; }
</style>
