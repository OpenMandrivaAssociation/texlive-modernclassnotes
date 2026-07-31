%global tl_name modernclassnotes
%global tl_revision 79800

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.0
Release:	%{tl_revision}.1
Summary:	Typesetting course notes, lecture handouts, and assignment worksheets
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/modernclassnotes
License:	lppl1.3c mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/modernclassnotes.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/modernclassnotes.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/modernclassnotes.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package contains a .sty file and a document class that provide a
clean, modern, and highly configurable framework for typesetting
academic course notes, lecture summary handouts, and assignment
worksheets. Key features include: Three specialized document modes:
'notes': For multi-lecture course manuals, semester guides, and books
with automated lecture tracking (\lecture). 'handout': For compact 1-2
page single-lecture summaries with integrated metadata banners.
'worksheet': For homework assignments and problem sets, featuring
student ID fields and togglable solution keys
(showsolutions=true/false). Seven curated color palettes: 'ocean',
'nord', 'midnight', 'emerald', 'burgundy', 'amethyst', and 'mono'. Rich
pedagogical callout environments for mathematics (theorem, lemma,
proposition, corollary, proof, definition), explanations (example,
remark, note, warning, tip, takeaways), and assessments (exercise,
solution, codebox). Zero heavy external dependencies: Built with a
lightweight, native box engine for seamless compilation out-of-the-box
across TeX Live, MiKTeX, and Overleaf.

