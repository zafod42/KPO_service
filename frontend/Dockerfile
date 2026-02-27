FROM node:18-alpine AS build
RUN npm install -g @angular/cli@17
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
EXPOSE 4200
# Запускаем с прокси-конфигом
CMD ["ng", "serve", "--host", "0.0.0.0", "--port", "4200", "--disable-host-check", "--proxy-config", "proxy.conf.json"]
