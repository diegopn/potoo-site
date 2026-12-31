<p align="center">
  <a href="https://diegopn.github.io/potoo-site/">
    <img src="src/assets/images/potoo-mark.svg" alt="Símbolo do Potoo IDE" width="112" />
  </a>
</p>

<h1 align="center">Potoo IDE Website</h1>

<p align="center">Site oficial do Potoo IDE, com downloads do aplicativo e manuais do IDE e dos interpretadores em português, inglês e espanhol.</p>

<p align="center">
  <a href="https://diegopn.github.io/potoo-site/">Site</a> ·
  <a href="https://diegopn.github.io/potoo-site/manual/">Manual</a> ·
  <a href="https://diegopn.github.io/potoo-site/#download">Download</a> ·
  <a href="https://github.com/diegopn/potoo-ide">Potoo IDE</a>
</p>

<p align="center">
  <a href="https://jekyllrb.com/"><img alt="Jekyll" src="https://img.shields.io/badge/Jekyll-CC0000?style=for-the-badge&amp;logo=jekyll&amp;logoColor=white"></a>
  <a href="https://pages.github.com/"><img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub_Pages-222222?style=for-the-badge&amp;logo=github&amp;logoColor=white"></a>
  <a href="https://developer.mozilla.org/docs/Web/HTML"><img alt="HTML" src="https://img.shields.io/badge/HTML-E34F26?style=for-the-badge&amp;logo=html5&amp;logoColor=white"></a>
</p>

- Apresenta o Potoo IDE, as opções de execução e os downloads por plataforma.
- Reúne o manual do aplicativo e as referências das linguagens e notações, com exemplos e limites de compatibilidade.
- Mantém a navegação, o tema e os recursos visuais compartilhados entre os três idiomas.

## Site e manuais

| Idioma | Página inicial | Manual e referências |
| --- | --- | --- |
| Português | [Site](https://diegopn.github.io/potoo-site/) | [Manual](https://diegopn.github.io/potoo-site/manual/) |
| English | [Website](https://diegopn.github.io/potoo-site/en/) | [Manual](https://diegopn.github.io/potoo-site/en/manual/) |
| Español | [Sitio](https://diegopn.github.io/potoo-site/es/) | [Manual](https://diegopn.github.io/potoo-site/es/manual/) |

## Estrutura do projeto

| Caminho | Função |
| --- | --- |
| `index.html`, `en/index.html` e `es/index.html` | Páginas iniciais e seus metadados. |
| `manual/`, `en/manual/` e `es/manual/` | Manual do IDE e referências dos interpretadores. |
| `_layouts/default.html` e `_includes/` | Layout, metadados, navegação, rodapé e controles compartilhados. |
| `_data/copy.yml` e `_config.yml` | Textos compartilhados, idiomas, versão de download e configuração do Jekyll. |
| `src/` | Estilos, scripts e imagens do site. |

## Prévia local

Com o [Jekyll instalado](https://jekyllrb.com/docs/installation/), execute na raiz do repositório:

```sh
jekyll serve
```

Abra [http://localhost:4000/potoo-site/](http://localhost:4000/potoo-site/). Ao atualizar um manual, confira a página e seus links nos três idiomas.

## Atualizar a versão da IDE

Use uma cópia do repositório da IDE no marcador da versão publicada. O comando sincroniza as descrições e capturas das lojas e a versão exibida no site.

```sh
python3 scripts/sync-ide-listing.py /caminho/para/potoo-ide
python3 scripts/sync-ide-listing.py /caminho/para/potoo-ide --check
```

Confira os links dos pacotes, o estado das lojas e a lista de perfis antes de publicar. A tabela do manual e os textos sobre plataformas são mantidos no site.

## Publicação

O GitHub Pages publica o site Jekyll a partir da raiz da branch `main`, com o caminho-base `/potoo-site`. As alterações começam no `develop` local, seguem para `origin/develop` e só depois são mescladas em `main`. Os manuais são mantidos neste repositório.

## Citação

Os metadados para citação estão em [`CITATION.cff`](CITATION.cff).
