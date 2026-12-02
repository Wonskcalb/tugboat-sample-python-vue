<script setup>
import { onMounted, ref } from "vue";

const notes = ref([]);
const text = ref("");
const error = ref("");

async function load() {
  const res = await fetch("/api/notes");
  if (!res.ok) throw new Error(String(res.status));
  notes.value = await res.json();
}

async function add() {
  try {
    const res = await fetch("/api/notes", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: text.value }),
    });
    if (!res.ok) throw new Error(String(res.status));
    text.value = "";
    error.value = "";
    await load();
  } catch {
    error.value = "cannot save note";
  }
}

onMounted(() => {
  load().catch(() => {
    error.value = "cannot load notes";
  });
});
</script>

<template>
  <main>
    <h1>Notes</h1>
    <form @submit.prevent="add">
      <input v-model="text" />
      <button type="submit">Add</button>
    </form>
    <p v-if="error">{{ error }}</p>
    <ul>
      <li v-for="note in notes" :key="note.id">{{ note.text }}</li>
    </ul>
  </main>
</template>
