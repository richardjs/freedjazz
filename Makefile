serve:
	hugo serve

render: render-scores render-book

render-scores:
	scripts/render_scores.py

render-book: book/cover.pdf
	scripts/render_book.py

clean:
	rm -f content/tunes/*/*.pdf
	rm -f content/tunes/*/*.mscz
	rm -f content/tunes/*/*.svg
	rm -f content/tunes/*/*.png
	rm -f content/*.pdf
	rm -f scores/*/*_tmp.mscx

book/cover.pdf: book/cover.html
	weasyprint book/cover.html book/cover.pdf

fresh: clean render

# vim: set noexpandtab sts=0:
