"""Schnelle geometrische Quellbeobachtung mit PDFium (keine OCR).

Engineunterschiede sind keine fehlenden Zeichen: PDFium erzeugt zusätzliche
Leer-/Zeilenwechselzeichen. Rohindizes und Zeichen bleiben erhalten.
"""
import statistics
import pypdfium2 as pdfium
import pypdfium2.raw as raw


class Page:
    def __init__(self,page):
        self.native=page
        self.width,self.height=page.get_size()
        self.rotation=page.get_rotation()
        self.chars=[]; self.images=[]; self.lines=[]; self.rects=[]; self.curves=[]
        self.annotations=raw.FPDFPage_GetAnnotCount(page)
        self.textpage=page.get_textpage()
        for i in range(self.textpage.count_chars()):
            code=raw.FPDFText_GetUnicode(self.textpage,i)
            c=chr(code) if 0<=code<=0x10ffff else '\ufffd'
            left,bottom,right,top=self.textpage.get_charbox(i,loose=True)
            self.chars.append({'text':c,'x0':left,'top':self.height-top,'x1':right,
                               'bottom':self.height-bottom})
        for obj in page.get_objects():
            if obj.type==raw.FPDF_PAGEOBJ_TEXT:
                continue
            left,bottom,right,top=obj.get_bounds()
            item={'x0':left,'top':self.height-top,'x1':right,'bottom':self.height-bottom}
            if obj.type==raw.FPDF_PAGEOBJ_IMAGE:
                self.images.append(item)
            else:
                # Includes path/form/shading; meaning remains visually unresolved.
                self.curves.append(item)

    def layout(self):
        # Fixed x scale across the page; never pack separate columns together.
        from .pipeline import page_blocks
        chars=[{'seq':i,'text':c['text'],'bbox':[c['x0'],c['top'],c['x1'],c['bottom']]}
               for i,c in enumerate(self.chars) if c['text'] not in ('\r','\n','\x00')]
        widths=[c['bbox'][2]-c['bbox'][0] for c in chars if c['text'].isalnum() and c['bbox'][2]>c['bbox'][0]]
        scale=statistics.median(widths) if widths else 4
        scale=max(1.5,min(scale,8))
        grouped=page_blocks(chars)
        by_id={c['seq']:c for c in chars}
        out=[]
        for line in grouped:
            result=''
            for index in sorted(line['members'],key=lambda i:(by_id[i]['bbox'][0],i)):
                c=by_id[index]
                position=max(0,round(c['bbox'][0]/scale))
                if position>len(result): result+=' '*(position-len(result))
                result+=c['text']
            out.append(result)
        return '\n'.join(out)

    def close(self):
        self.textpage.close(); self.native.close()


class Pages:
    def __init__(self,pdf): self.pdf=pdf
    def __len__(self): return len(self.pdf)
    def __iter__(self):
        for index in range(len(self.pdf)):
            yield Page(self.pdf[index])


class Document:
    def __init__(self,path):
        self.pdf=pdfium.PdfDocument(path)
        self.pages=Pages(self.pdf)
    def __enter__(self): return self
    def __exit__(self,*args): self.pdf.close()
