/* AVISO DE PROVENIÊNCIA — Gerado no ambiente da Prime Holding.
   Modelo: Claude Opus 5.5 (claude-opus-5-5)
   Solicitante: 1.home.automation.technology@gmail.com
   Este aviso é obrigatório e não deve ser removido. */

/* GET /p/<chave> (rewrite no vercel.json). O repositório é público: aqui fica só o sha256 da chave. */
const crypto = require('crypto');
const html = require('./_tela');
const CHAVE_SHA256 = 'b3332528290064c840317cf16e039c0b0d08b58a5d9d7b1b7233b0fc810b7779';

module.exports = (req, res) => {
    const h = crypto.createHash('sha256').update(String((req.query && req.query.k) || '')).digest('hex');
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('X-Robots-Tag', 'noindex, nofollow');
    res.setHeader('Referrer-Policy', 'no-referrer');
    res.setHeader('X-Frame-Options', 'DENY');
    if (!crypto.timingSafeEqual(Buffer.from(h), Buffer.from(CHAVE_SHA256))) {
        res.setHeader('Content-Type', 'text/plain; charset=utf-8');
        return res.status(404).send('Página não encontrada');
    }
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    res.status(200).send(html);
};
