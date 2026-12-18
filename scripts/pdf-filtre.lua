-- Retire les liens vers les fichiers du dépôt (le texte reste) et les lignes « Retour au rapport ».
function Link(el)
  if el.target:match("^https?://") then return el end
  return el.content
end
function Para(el)
  local t = pandoc.utils.stringify(el)
  if t == "Retour au rapport" then return {} end
  return el
end
