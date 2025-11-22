FROM node:slim

WORKDIR /var/www/html

COPY front/package.json .

RUN npm install -g pnpm

RUN pnpm install

ENTRYPOINT [ "pnpm"]

CMD [ "pnpm", "run", "dev" ]