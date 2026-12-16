-- biaani-fisica.lua: ayudas en Lua para biaani-fisica.sty
biaani = biaani or {}

-- Tabla vacía para la hoja experimental: columna de número + ncols columnas iguales.
function biaani.tabladatos(ncols, nfilas, encabezado)
  local spec = "|>{\\centering\\arraybackslash}p{5mm}|" .. string.rep(">{\\centering\\arraybackslash}X|", ncols)
  local t = { "\\begin{tabularx}{\\linewidth}{" .. spec .. "}\\hline", "\\# & " .. encabezado .. "\\\\\\hline" }
  for i = 1, nfilas do
    t[#t + 1] = tostring(i) .. string.rep(" & ", ncols) .. "\\\\\\hline"
  end
  t[#t + 1] = "\\end{tabularx}"
  tex.sprint(table.concat(t, " "))
end
