-- biaani.lua: lógica de autochecks para las guías y exámenes Biaani (LuaLaTeX).
-- Modo solucionario: se activa si el nombre del trabajo termina en "-sol":
--   latexmk -lualatex -jobname=F3-guia-sol F3-guia.tex
biaani = biaani or {}
local B = biaani

B.solucion = (tex.jobname:match("%-sol$") ~= nil)
B.banco = {}
B.nbanco = 0
B.codigo = { items = {}, senuelos = {} }

-- Activa \biasoltrue y comandos opcionales solo en modo solucionario
function B.setsol()
  if B.solucion then tex.sprint("\\biasoltrue") end
end
function B.solcmd(cs)
  if B.solucion then tex.sprint("\\" .. cs) end
end

-- Barajado determinista: el mismo PDF siempre sale igual
local function baraja(t, semilla)
  math.randomseed(semilla)
  for i = #t, 2, -1 do
    local j = math.random(i)
    t[i], t[j] = t[j], t[i]
  end
  return t
end

local function sin_repetidos(t)
  local visto, out = {}, {}
  for _, v in ipairs(t) do
    local k = type(v) == "table" and v.d or v
    if not visto[k] then visto[k] = true; out[#out + 1] = v end
  end
  return out
end

-- Banco de respuestas
function B.agrega(display)
  B.banco[#B.banco + 1] = display
end

function B.imprimeBanco()
  B.nbanco = B.nbanco + 1
  local t = sin_repetidos(baraja({ table.unpack(B.banco) }, 1000 + B.nbanco))
  for _, v in ipairs(t) do
    tex.sprint("\\bancoitem{" .. v .. "}")
  end
  B.banco = {}
end

-- Código secreto
function B.codigoInicio()
  B.codigo = { items = {}, senuelos = {} }
end
function B.pista(display, letra)
  local it = B.codigo.items
  it[#it + 1] = { d = display, l = letra }
end
function B.senueloCodigo(display, letra)
  local s = B.codigo.senuelos
  s[#s + 1] = { d = display, l = letra }
end
function B.imprimeClave()
  local t = {}
  for _, v in ipairs(B.codigo.items) do t[#t + 1] = v end
  for _, v in ipairs(B.codigo.senuelos) do t[#t + 1] = v end
  t = sin_repetidos(baraja(t, 2000 + #t))
  for _, v in ipairs(t) do
    tex.sprint("\\claveitem{" .. v.d .. "}{" .. v.l .. "}")
  end
end
function B.imprimePalabra()
  for i, v in ipairs(B.codigo.items) do
    tex.sprint("\\cajaletra{" .. i .. "}{" .. (B.solucion and v.l or "") .. "}")
  end
end
