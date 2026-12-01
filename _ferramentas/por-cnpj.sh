#!/usr/bin/env bash
# AVISO DE PROVENIÊNCIA — Gerado no ambiente da Prime Holding.
# Modelo: Claude Opus 5.5 (claude-opus-5-5)
# Solicitante: ver git config user.email
# Este aviso é obrigatório e não deve ser removido.
#
# Põe o CNPJ na linha do © da página inicial e tira a linha separada (1ª versão).
# Só grava se achar o texto do © exatamente uma vez. Pode rodar mais de uma vez.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I - index.html <<'PY'
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
CNPJ = '<span style="white-space:nowrap">CNPJ 54.461.048/0001-26</span>'
novo = re.sub(r'<p style="text-align:center;margin:0;padding:12px[^>]*>Home Automation Technology · '
              r'(?:<span[^>]*>)?CNPJ 54\.461\.048/0001-26(?:</span>)?</p>\r?\n?', '', s)
alvo = 'Home Automation Technology. Todos os direitos reservados'
if 'Home Automation Technology · ' + CNPJ in novo:
    print('O CNPJ já está na linha do ©.')
elif novo.count(alvo) != 1:
    sys.exit('Não achei a linha do © exatamente uma vez. Nada mudou.')
else:
    novo = novo.replace(alvo, 'Home Automation Technology · ' + CNPJ + '. Todos os direitos reservados')
if novo != s:
    open(p, 'w', encoding='utf-8', newline='').write(novo)
print('CNPJ na página:', novo.count('54.461.048'))
PY
git --no-pager diff --stat -- index.html
