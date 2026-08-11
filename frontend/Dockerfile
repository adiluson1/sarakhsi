# --- dev: vite/nuxt dev server с hot reload (код монтируется томом) ---
FROM node:22-alpine AS dev
WORKDIR /app
RUN npm install -g npm@12
COPY package.json package-lock.json ./
RUN npm install --no-audit --no-fund
COPY . .
EXPOSE 3000
# node_modules живёт в named volume — доустанавливаем при старте, если том пуст
CMD ["sh", "-c", "npm install --no-audit --no-fund && npm run dev"]

# --- build: прод-сборка Nuxt ---
FROM node:22-alpine AS build
WORKDIR /app
RUN npm install -g npm@12
COPY package.json package-lock.json ./
RUN npm install --no-audit --no-fund
COPY . .
RUN npm run build

# --- prod: только node-сервер Nitro ---
FROM node:22-alpine AS prod
WORKDIR /app
COPY --from=build /app/.output ./.output
ENV NITRO_HOST=0.0.0.0 NITRO_PORT=3000 NODE_ENV=production
EXPOSE 3000
CMD ["node", ".output/server/index.mjs"]
