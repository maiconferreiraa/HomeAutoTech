/* AVISO DE PROVENIÊNCIA — Gerado no ambiente da Prime Holding.
   Modelo: Claude Opus 5.5 (claude-opus-5-5)
   Solicitante: ver git config user.email
   Este aviso é obrigatório e não deve ser removido. */
/* Formulário (2026-12-01): abre a conversa no WhatsApp com os dados preenchidos, sem enviar
   nada a servidor. Sem JavaScript, o formulário segue o envio antigo (reserva). */
(function () {
  var ZAP = '5531995012927'
  var campo = document.querySelector('form [name="Nome"]')
  var form = campo && campo.form
  if (!form) return

  var email = form.querySelector('[name="email"]')
  if (email) { email.required = false; email.removeAttribute('aria-required') }
  var botao = form.querySelector('[type="submit"]')
  if (botao) {
    var icone = botao.querySelector('i, svg')
    botao.textContent = ' Enviar pelo WhatsApp'
    if (icone) botao.prepend(icone)
  }

  function mensagem() {
    var ordem = [], campos = {}
    new FormData(form).forEach(function (v, k) {
      if (k.charAt(0) === '_' || typeof v !== 'string' || !v.trim()) return
      k = k.replace('[]', '')
      if (k === 'email') k = 'E-mail'
      if (!campos[k]) { campos[k] = []; ordem.push(k) }
      campos[k].push(v.trim())
    })
    return ['Olá! Vim pelo site e quero um orçamento.']
      .concat(ordem.map(function (k) { return k + ': ' + campos[k].join(', ') })).join('\n')
  }

  var aviso, link
  form.addEventListener('submit', function (e) {
    e.preventDefault()
    e.stopImmediatePropagation()
    var isca = form.querySelector('[name="_honey"]')
    if (isca && isca.value) return
    if (!aviso) {
      aviso = document.createElement('p')
      aviso.setAttribute('role', 'status')
      aviso.style.cssText = 'margin-top:14px;text-align:center'
      link = document.createElement('a')
      link.target = '_blank'
      link.rel = 'noopener'
      link.textContent = 'toque aqui'
      link.style.color = '#22d3ee'
      aviso.append('No WhatsApp, toque em enviar para concluir. Se não abriu, ', link, '.')
      ;(botao || form.lastElementChild).insertAdjacentElement('afterend', aviso)
    }
    link.href = 'https://wa.me/' + ZAP + '?text=' + encodeURIComponent(mensagem())
    // Clique em link comum, para a medição de contatos do site tratar como os demais links.
    link.click()
  }, true)
})()
