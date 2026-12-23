FROM node:24.19.0-bookworm-slim
WORKDIR /lab
COPY --chown=node:node package.json graph.ts cli.ts server.ts test.ts ./
COPY --chown=node:node fixtures/ fixtures/
ENV KG_DATA=/lab/state
RUN mkdir -p /lab/state && chown node:node /lab/state
USER node
CMD ["node","cli.ts","demo"]
