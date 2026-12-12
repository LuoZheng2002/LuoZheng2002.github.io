import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';

export default defineConfig({
  site: 'https://zhengluo-ai.com',
  output: 'static',
  integrations: [mdx()],
});
