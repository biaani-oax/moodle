% biaani-guia.cls v0.2: guías Biaani en MEDIA CARTA (13.97 x 21.59 cm). Requiere LuaLaTeX.
%   Alumno:        latexmk -lualatex guia.tex
%   Solucionario:  latexmk -lualatex -jobname=guia-sol guia.tex
% Cambios v0.2: marca en biaani-marca.sty; \respuesta{} ahora es dato para Python (la línea en blanco es \hueco);
% nuevos entornos competencia, ejercicio, problema, codigosecreto; \borra (desvanecimiento); \bancorespuestas; \tira.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{biaani-guia}[2026/11/30 v0.2 Guias Biaani media carta]
\LoadClass[10pt,twoside]{article}

% ---------- Página ----------
\RequirePackage[paperwidth=139.7mm,paperheight=215.9mm,inner=17mm,outer=12mm,
  top=19mm,bottom=19mm,headsep=5mm,footskip=10mm]{geometry}
\RequirePackage{biaani-marca}
\RequirePackage{fancyhdr,enumitem,multicol}
\RequirePackage[most]{tcolorbox}
\graphicspath{{marca/}{iconos/}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt plus 1pt}
\linespread{1.12}
\raggedbottom
\IfFileExists{ragged2e.sty}{\RequirePackage{ragged2e}\AtBeginDocument{\RaggedRight}}{\AtBeginDocument{\raggedright}}
\setlength{\emergencystretch}{1.5em}
\AtBeginDocument{\color{carbon}}

% Imagen opcional: si el archivo no existe, no rompe la compilación
\NewDocumentCommand\imgsi{O{} m}{\IfFileExists{#2.pdf}{\includegraphics[#1]{#2}}{\IfFileExists{#2.png}{\includegraphics[#1]{#2}}{}}}

% ---------- Datos de la guía ----------
\newcommand\@guiatitulo{Título de la guía}
\newcommand\@guiasub{}
\newcommand\@guianivel{1}
\newcommand\@guiatema{Matemáticas}
\newcommand\@guiaicono{pi}
\newcommand\@guiaclave{MAT-00}
\newcommand\guiatitulo[1]{\renewcommand\@guiatitulo{#1}}
\newcommand\guiasubtitulo[1]{\renewcommand\@guiasub{#1}}
\newcommand\guianivel[1]{\renewcommand\@guianivel{#1}}
\newcommand\guiatema[1]{\renewcommand\@guiatema{#1}}
\newcommand\guiaicono[1]{\renewcommand\@guiaicono{#1}}
\newcommand\guiaclave[1]{\renewcommand\@guiaclave{#1}}

% ---------- Encabezado y pie ----------
\pagestyle{fancy}\fancyhf{}
\renewcommand\headrulewidth{0pt}
\fancyhead[LE]{\small\titulos\color{azul}Biaani\color{carbon}\ \textbullet\ Nivel \@guianivel}
\fancyhead[RO]{\small\color{carbon}\@guiatitulo\ifbiasol\ \textbullet\ \textcolor{naranjatinta}{SOLUCIONARIO}\fi}
\fancyfoot[LE,RO]{\tikz[baseline=(n.base)]\node[fill=azul,text=hueso,rounded corners=6pt,inner xsep=7pt,inner ysep=3pt,font=\small\bfseries](n){\thepage};}
\fancyfoot[RE,LO]{\footnotesize\ttfamily\color{carbon!60}\@guiaclave}

% ---------- Títulos ----------
\renewcommand\section{\@startsection{section}{1}{0pt}{10pt plus 2pt}{5pt}{\titulos\Large\color{azul}}}
\renewcommand\subsection{\@startsection{subsection}{2}{0pt}{8pt plus 2pt}{3pt}{\titulos\large\color{carbon}}}
\setcounter{secnumdepth}{0}
\newcommand\nivel[1]{\pildora[carbon]{hueso}{Nivel #1}}

% ---------- Cajas didácticas ----------
% Regla: verde y naranja NUNCA como color de texto sobre hueso; en títulos usamos sus versiones "tinta".
\tcbset{biaani/.style={enhanced,breakable,arc=3mm,boxrule=0pt,left=3mm,right=3mm,top=2mm,bottom=2mm,
  fonttitle=\titulos\normalsize,coltitle=carbon,attach boxed title to top left={xshift=3mm,yshift=-2.5mm},
  boxed title style={arc=2mm,boxrule=0pt,left=1.5mm,right=1.5mm,top=0.6mm,bottom=0.6mm},before skip=8pt,after skip=8pt}}
\newcommand\ico[1]{\IfFileExists{#1.pdf}{\raisebox{-0.2em}{\includegraphics[height=1.15em]{#1}}\,}{}}
\newtcolorbox{competencia}[1][Competencia]{biaani,colback=carbon,colupper=hueso,boxed title style={colback=azul},coltitle=hueso,title={\ico{diana}#1}}
\newtcolorbox{definicion}[1][Definición]{biaani,colback=azultinte!45,boxed title style={colback=azul},coltitle=hueso,title={\ico{libro}#1}}
\newtcolorbox{ejemplo}[1][Ejemplo]{biaani,colback=white,borderline west={1.2mm}{0pt}{verde},boxed title style={colback=verde},title={\ico{lapiz}#1}}
\newtcolorbox{reto}[1][¿Y si…?]{biaani,colback=naranjatinte!50,boxed title style={colback=naranja},title={\ico{cohete}#1}}
\newtcolorbox{dinamica}[1][Dinámica]{biaani,colback=verdetinte!55,boxed title style={colback=verde},title={\ico{rompecabezas}#1}}
\newtcolorbox{ojo}[1][¡Ojo!]{biaani,colback=white,boxrule=0.6pt,colframe=naranjatinta,boxed title style={colback=naranjatinta},coltitle=hueso,title={#1}}
\newtcolorbox{logro}{biaani,colback=carbon,colupper=hueso,fontupper=\small}

% ---------- Desvanecimiento en ejemplos ----------
% \borra{paso}: el alumno ve un hueco punteado del tamaño del paso; el solucionario lo muestra en azul.
\NewDocumentCommand\borra{m}{\ifbiasol\textcolor{azul}{\mbox{#1}}\else
  \tikz[baseline=(b.base)]\node[draw=carbon!45,dashed,rounded corners=2pt,inner sep=2pt](b){\phantom{#1}\hspace{3mm}};\fi}

% ---------- Ejercicios y problemas ----------
% \begin{ejercicio}[F3-E01] ... \respuesta[\tfrac56]{5/6} \verifica{1/2+1/3} \senuelo[\tfrac25]{2/5} \end{ejercicio}
\NewDocumentCommand\numbiaani{m}{\tikz[baseline=(e.base)]\node[circle,fill=azul,text=hueso,inner sep=1.2pt,minimum size=1.3em,font=\footnotesize\bfseries](e){#1};}
\newcounter{ejercicio}
\NewDocumentEnvironment{ejercicio}{o}
  {\par\smallskip\refstepcounter{ejercicio}\noindent\numbiaani{\theejercicio}\enspace}
  {\IfValueT{#1}{\hfill{\scriptsize\ttfamily\color{carbon!45}#1}}\par}
\newcounter{problema}
\NewDocumentEnvironment{problema}{o}
  {\par\medskip\refstepcounter{problema}\noindent\pildora[naranja]{carbon}{Problema \theproblema}\par\nopagebreak}
  {\IfValueT{#1}{\hfill{\scriptsize\ttfamily\color{carbon!45}#1}}\par}

% ---------- Autocheck 1: banco de respuestas ----------
\newcommand\bancoitem[1]{\tikz[baseline=(x.base)]\node[fill=white,draw=azul,rounded corners=3pt,inner sep=3pt](x){#1};\hspace{2.5mm}\allowbreak}
\newcommand\bancorespuestas{%
  \begin{tcolorbox}[biaani,colback=azultinte!35,boxed title style={colback=azul},coltitle=hueso,title={Banco de respuestas}]
  {\small Si tu resultado no está aquí, revisa tu procedimiento antes de seguir.}\par\smallskip
  \directlua{biaani.imprimeBanco()}\end{tcolorbox}}

% ---------- Autocheck 2: código secreto ----------
% \begin{codigosecreto} \pista{enunciado}[\tfrac34]{3/4}{O} ... \senuelocodigo[\tfrac25]{2/5}{X} \end{codigosecreto}
\newcommand\cajaletra[2]{\tikz[baseline=(c.base)]\node[draw=carbon,line width=0.8pt,minimum size=7mm,
  font=\titulos\large,text=azul,label={[font=\tiny,text=carbon!60]below:#1}](c){#2};\hspace{1mm}}
\newcommand\claveitem[2]{\tikz[baseline=(x.base)]\node[draw=carbon!40,rounded corners=2pt,inner sep=3pt](x){#1\enspace$\to$\enspace\textbf{#2}};\hspace{2mm}\allowbreak}
\newtcolorbox{codigocaja}[1]{biaani,colback=naranjatinte!45,boxed title style={colback=naranja},title={#1}}
% (en un .cls la @ ya es letra: no usar \makeatletter/\makeatother aquí)
\NewDocumentCommand\pista{m o m m}{%
  \IfNoValueTF{#2}{\def\bia@disp{\ensuremath{#3}}}{\def\bia@disp{\ensuremath{#2}}}%
  \directlua{biaani.pista("\luaescapestring{\detokenize\expandafter{\bia@disp}}","\luaescapestring{#4}")}%
  \item #1\hfill\cajaletra{}{\ifbiasol#4\fi}}
\NewDocumentCommand\senuelocodigo{o m m}{%
  \IfNoValueTF{#1}{\def\bia@disp{\ensuremath{#2}}}{\def\bia@disp{\ensuremath{#1}}}%
  \directlua{biaani.senueloCodigo("\luaescapestring{\detokenize\expandafter{\bia@disp}}","\luaescapestring{#3}")}}
\NewDocumentEnvironment{codigosecreto}{O{Código secreto}}
  {\directlua{biaani.codigoInicio()}\begin{codigocaja}{#1}
   {\small Resuelve cada pista, busca tu resultado en la clave y escribe su letra en el cuadro.}
   \begin{enumerate}}
  {\end{enumerate}\smallskip\textbf{Clave}\par\directlua{biaani.imprimeClave()}\par\medskip
   \textbf{Palabra secreta}\par\directlua{biaani.imprimePalabra()}\end{codigocaja}}

% ---------- Figuras: tira de fracciones (TikZ) ----------
% \tira{partes}{coloreadas}[color]   ej. \tira{6}{3}
\NewDocumentCommand\tira{m m O{verde}}{\begin{tikzpicture}[x=9cm/#1,y=6mm]
  \foreach \i in {1,...,#1}{\ifnum\i>#2\relax\def\c{white}\else\def\c{#3}\fi
    \filldraw[fill=\c,draw=carbon,line width=0.6pt] (\i-1,0) rectangle (\i,1);}
  \end{tikzpicture}}

% ---------- Espacio para resolver: cuadrícula de puntos ----------
\NewDocumentCommand\espacio{O{3}}{\par\noindent\begin{tikzpicture}
  \pgfmathsetmacro\anchocm{floor(\linewidth/0.5cm)*0.5}
  \foreach \x in {0,0.5,...,\anchocm}{\foreach \y in {0,0.5,...,#1}{\fill[carbon!55] (\x,\y) circle (0.5pt);}}
  \end{tikzpicture}\par}

% ---------- Semáforo de autoevaluación ----------
\newcommand\semaforo{\subsection{¿Cómo me fue?}Colorea la que va contigo:\par\smallskip
  \pildora[verdetinte]{carbon}{Lo entendí y lo puedo explicar}\par\smallskip
  \pildora[azultinte]{carbon}{Me falta práctica}\par\smallskip
  \pildora[naranjatinte]{carbon}{Necesito ayuda}\par}

% Listas
\setlist{leftmargin=*,itemsep=2pt,topsep=3pt}
\setlist[enumerate,1]{label=\numbiaani{\arabic*}}

% ---------- Portada (las imágenes son opcionales) ----------
\newcommand\portada{\thispagestyle{empty}%
\begin{tikzpicture}[remember picture,overlay]
  \fill[hueso] (current page.south west) rectangle (current page.north east);
  \begin{scope}
    \clip ($(current page.south west)+(0,4.2cm)$) rectangle ($(current page.north east)+(0,-5.4cm)$);
    \node[anchor=center] at ($(current page.center)+(0,-0.6cm)$) {\imgsi[width=1.7\paperwidth]{patron}};
    \fill[hueso,opacity=0.78] (current page.south west) rectangle (current page.north east);
  \end{scope}
  \fill[carbon] (current page.north west) -- (current page.north east) -- ($(current page.north east)+(0,-4.4cm)$)
     .. controls ($(current page.north)+(2cm,-5.2cm)$) and ($(current page.north)+(-2cm,-4.0cm)$) .. ($(current page.north west)+(0,-4.9cm)$) -- cycle;
  \node[text=hueso,font=\titulos\fontsize{30}{32}\selectfont] at ($(current page.north)+(0,-2.2cm)$) {\imgsi[width=8.6cm]{logo-oscuro}\IfFileExists{logo-oscuro.pdf}{}{Biaani}};
  \fill[white] ($(current page.center)+(0,1.5cm)$) circle (2.3cm);
  \draw[carbon,line width=1.6pt] ($(current page.center)+(0,1.5cm)$) circle (2.3cm);
  \node at ($(current page.center)+(0,1.5cm)$) {\imgsi[width=2.9cm]{\@guiaicono}};
  \fill[hueso,rounded corners=4mm] ($(current page.center)+(-5.6cm,-1.25cm)$) rectangle ($(current page.center)+(5.6cm,-4.35cm)$);
  \node[text width=11cm,align=center,font=\titulos\fontsize{25}{28}\selectfont,text=carbon] (t) at ($(current page.center)+(0,-2.15cm)$) {\@guiatitulo};
  \node[below=1mm of t,text width=10.5cm,align=center,font=\normalsize,text=carbon] (s) {\@guiasub};
  \node[below=3mm of s] {\nivel{\@guianivel}\ \pildora[azul]{hueso}{\@guiatema}};
  \fill[carbon] (current page.south west) rectangle ($(current page.south east)+(0,3.0cm)$);
  \fill[azul]    ($(current page.south west)+(0,3.0cm)$) rectangle ++(\paperwidth/3,0.35cm);
  \fill[verde]   ($(current page.south west)+(\paperwidth/3,3.0cm)$) rectangle ++(\paperwidth/3,0.35cm);
  \fill[naranja] ($(current page.south west)+(2\paperwidth/3,3.0cm)$) rectangle ++(\paperwidth/3,0.35cm);
  \node[anchor=west,text=hueso,font=\small] at ($(current page.south west)+(1.2cm,1.9cm)$) {Nombre: \rule[-1pt]{5.6cm}{0.4pt}};
  \node[anchor=west,text=hueso,font=\small] at ($(current page.south west)+(1.2cm,1.0cm)$) {Grupo: \rule[-1pt]{2.2cm}{0.4pt}\quad Fecha: \rule[-1pt]{2.2cm}{0.4pt}};
  \node[anchor=east,text=hueso!70,font=\footnotesize\ttfamily] at ($(current page.south east)+(-1.0cm,1.0cm)$) {\@guiaclave};
\end{tikzpicture}\null\newpage}
