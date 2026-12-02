import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

const proxy = { "/api": "http://localhost:8081" };

export default defineConfig({
  plugins: [vue()],
  server: { proxy },
  preview: { proxy, allowedHosts: true },
});
