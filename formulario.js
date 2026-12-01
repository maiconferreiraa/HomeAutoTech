/* AVISO DE PROVENIÊNCIA — Gerado no ambiente da Prime Holding.
   Modelo: Claude Opus 5.5 (claude-opus-5-5)
   Solicitante: ver git config user.email
   Este aviso é obrigatório e não deve ser removido. */
/* Formulário (2026-12-01): "Enviando...", trava clique duplo e, se o serviço demorar 8 s,
   oferece mandar os mesmos dados pelo WhatsApp. O envio normal segue correndo. */
(function () {
  var ZAP = '5531995012927', ESPERA = 8000
  var campo = document.querySelector('form [name="Nome"], form [name="nome"]')
  var form = campo && campo.form
  if (!form) return
  var enviando = false, relogio, botao, original, aviso

  form.addEventListener('submit', function (e) {
    if (enviando) { e.preventDefault(); e.stopImmediatePropagation(); return }
    enviando = true
    botao = form.querySelector('[type="submit"], button:not([type])')
    if (botao) {
      original = botao.innerHTML
      botao.textContent = 'Enviando...'
      botao.setAttribute('aria-disabled', 'true')
      botao.style.opacity = '.7'
    }
    relogio = setTimeout(oferecer, ESPERA)
  }, true)

  function oferecer() {
    var partes = ['Olá! Tentei enviar pelo site:']
    new FormData(form).forEach(function (v, k) {
      if (k.charAt(0) === '_' || typeof v !== 'string' || !v.trim()) return
      partes.push(k.replace('[]', '') + ': ' + v.trim())
    })
    aviso = document.createElement('div')
    aviso.setAttribute('role', 'status')
    aviso.style.cssText = 'margin-top:14px;text-align:center'
    var p = document.createElement('p')
    p.textContent = 'Está demorando mais que o normal. Se preferir, mande pelo WhatsApp:'
    var a = document.createElement('a')
    a.href = 'https://wa.me/' + ZAP + '?text=' + encodeURIComponent(partes.join('\n'))
    a.target = '_blank'
    a.rel = 'noopener'
    a.textContent = 'Enviar pelo WhatsApp'
    a.style.cssText = 'display:inline-block;margin-top:8px;padding:14px 24px;border-radius:999px;background:#25d366;color:#06240f;font-weight:700;text-decoration:none'
    aviso.append(p, a)
    ;(botao || form.lastElementChild).insertAdjacentElement('afterend', aviso)
  }

  // Voltar do navegador: a página reaparece como estava, então destrava.
  window.addEventListener('pageshow', function (e) {
    if (!e.persisted) return
    clearTimeout(relogio)
    enviando = false
    if (aviso) aviso.remove()
    if (botao) { botao.innerHTML = original; botao.removeAttribute('aria-disabled'); botao.style.opacity = '' }
  })
})()
