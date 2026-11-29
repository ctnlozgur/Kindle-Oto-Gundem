from ebooklib import epub
from datetime import datetime

def build_epub(chapters, output_path="gunluk_bulten.epub"):
    today_str = datetime.now().strftime("%d %B %Y")
    book = epub.EpubBook()
    
    # Meta veriler (Kindle kütüphanesinde görünecek isim)
    book.set_identifier(f"daily-digest-{datetime.now().strftime('%Y%m%d')}")
    book.set_title(f"Sabah Bülteni - {today_str}")
    book.set_language("tr")
    book.add_author("Kişisel AI Editör")

    # Kindle E-Ink ekranı için optimize edilmiş CSS
    style = """
    body { font-family: Georgia, serif; line-height: 1.6; margin: 5%; }
    h1 { font-size: 1.6em; border-bottom: 1px solid #000; padding-bottom: 0.3em; }
    h2 { font-size: 1.25em; margin-top: 1.5em; }
    p { text-align: justify; margin-bottom: 1em; }
    small { color: #555; font-style: italic; }
    """
    nav_css = epub.EpubItem(uid="style_nav", file_name="style/nav.css", media_type="text/css", content=style)
    book.add_item(nav_css)

    epub_chapters = []
    for idx, ch in enumerate(chapters, 1):
        c = epub.EpubHtml(title=ch["title"], file_name=f"chap_{idx}.xhtml", lang="tr")
        c.content = f"<h1>{ch['title']}</h1>\n{ch['html_content']}"
        c.add_item(nav_css)
        book.add_item(c)
        epub_chapters.append(c)

    # İçindekiler (Table of Contents) ve okuma sırası (Spine)
    book.toc = tuple(epub_chapters)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav"] + epub_chapters

    epub.write_epub(output_path, book, {})
    return output_path
