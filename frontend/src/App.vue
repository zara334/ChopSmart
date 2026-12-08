<script setup>
import HomeView from './views/HomeView.vue'
</script>

<template>
  <header class="site-header">
    <h1>ChopSmart</h1>
    <p>Tell us what's in your kitchen and we'll suggest a Nigerian dish to cook.</p>
  </header>
  <main>
    <HomeView />
  </main>
</template>

<style scoped>
.site-header {
  max-width: 960px;
  margin: 0 auto;
  padding: 2.5rem 1.25rem 1rem;
}
.site-header h1 {
  margin: 0;
  font-size: 2.25rem;
  color: var(--accent);
}
.site-header p {
  margin: 0.25rem 0 0;
  color: var(--muted);
}
main {
  max-width: 960px;
  margin: 0 auto;
  padding: 0 1.25rem 3rem;
}
</style>
