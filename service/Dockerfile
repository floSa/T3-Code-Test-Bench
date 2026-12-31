# T3 Code et deux agents (OpenCode, Pi) dans une cage : système Debian minimal, compte ordinaire, versions figées.
# L'archive de T3 Code est posée par installer.sh dans donnees/telechargements/, empreinte déjà vérifiée.
FROM node:26.15.1-trixie-slim@sha256:a74d637856659a6f5bb7e8e815a0c9c0be1901711ae0d0279c1e8a53e8d0c27e
ARG T3_VERSION OPENCODE_VERSION PI_VERSION
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl git procps python3 ripgrep tcpdump \
 && rm -rf /var/lib/apt/lists/*
RUN npm install -g --no-audit --no-fund --allow-scripts=@opencode/cli "@opencode/cli@${OPENCODE_VERSION}" \
 && npm install -g --no-audit --no-fund --ignore-scripts "@earendil-works/pi-coding-agent@${PI_VERSION}"
COPY t3-${T3_VERSION}-linux-x64.tar.gz /tmp/t3.tgz
RUN mkdir -p /opt/t3 && tar -xzf /tmp/t3.tgz -C /opt/t3 --strip-components=1 && rm /tmp/t3.tgz && ln -s /opt/t3/t3 /usr/local/bin/t3
# Claude Code sans compte : l'adresse et la clé du modèle local ne sont données qu'à lui (Pi les prendrait aussi, sinon)
RUN printf '#!/bin/sh\n[ -n "$CLAUDE_LOCAL_URL" ] && export ANTHROPIC_BASE_URL="$CLAUDE_LOCAL_URL" ANTHROPIC_AUTH_TOKEN="$LLM_CENTRAL_KEY"\nexec /opt/claude/claude "$@"\n' > /usr/local/bin/claude && chmod +x /usr/local/bin/claude
RUN mkdir -p /home/essai /projets && chown node:node /home/essai /projets
ENV HOME=/home/essai
USER node
WORKDIR /projets
EXPOSE 3773
CMD ["t3", "serve", "--host", "0.0.0.0", "--port", "3773"]
