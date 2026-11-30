/* AVISO DE PROVENIÊNCIA — Gerado no ambiente da Prime Holding.
   Modelo: Claude Opus 5.5 (claude-opus-5-5)
   Solicitante: 1.home.automation.technology@gmail.com
   Este aviso é obrigatório e não deve ser removido. */

/* POST /api/entrar {senha} -> {token}. Único lugar que confere a senha, sempre sem cache.
   Limite: 5 erros por IP e 100 no total a cada 15 min. A contagem fica na memória da
   instância da Vercel: zera se ela reiniciar, e cada instância conta a sua. */
const crypto = require('crypto');
const { responder, tokenSessao } = require('./_comum');

const JANELA = 15 * 60000, MAX_IP = 5, MAX_TOTAL = 100;
const erros = new Map();
let total = { n: 0, ate: 0 };
const sha = s => crypto.createHash('sha256').update(s).digest();

module.exports = async (req, res) => {
    if (req.method !== 'POST') return responder(res, 405, { erro: 'metodo' });
    const esperado = tokenSessao();
    if (!esperado) return responder(res, 503, { erro: 'configuracao' });
    const agora = Date.now();
    for (const [k, v] of erros) if (v.ate <= agora) erros.delete(k);
    if (total.ate <= agora) total = { n: 0, ate: agora + JANELA };
    const ip = String(req.headers['x-real-ip'] || 'desconhecido'); // definido pela Vercel
    const reg = erros.get(ip) || { n: 0, ate: agora + JANELA };
    const ate = reg.n >= MAX_IP ? reg.ate : total.n >= MAX_TOTAL ? total.ate : 0;
    if (ate) {
        res.setHeader('Retry-After', String(Math.ceil((ate - agora) / 1000)));
        return responder(res, 429, { erro: 'limite', minutos: Math.ceil((ate - agora) / 60000) });
    }
    let senha = '';
    try { senha = req.body && req.body.senha; } catch (e) { /* JSON inválido */ }
    const ok = typeof senha === 'string' && crypto.timingSafeEqual(sha(senha), sha(process.env.PAINEL_SENHA));
    if (ok) { erros.delete(ip); return responder(res, 200, { token: esperado }); }
    reg.n++; total.n++; erros.set(ip, reg); // conta antes da espera: pedidos simultâneos não escapam
    await new Promise(r => setTimeout(r, 800));
    responder(res, 401, { erro: 'senha' });
};
