"""Export an editable Word edition and restore the full-resolution publication figures.

Windows with Microsoft Word is required. Install the optional dependencies listed
in scripts/requirements-word.txt. Outputs are written under outputs/word-export/.
"""
import argparse
from pathlib import Path
import os
import re
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ('Preprint', 'Manuscript_EN', 'Manuscript_ZH', 'Supplementary_Information', 'Synopsis')


def export(edition):
    if os.name != 'nt':
        raise SystemExit('This optional typesetting step uses Microsoft Word for Windows.')
    import pymupdf
    from PIL import Image, ImageChops, ImageStat
    from win32com.client import DispatchEx

    paper = ROOT / 'paper'
    output = ROOT / 'outputs' / 'word-export'
    output.mkdir(exist_ok=True, parents=True)
    md = (paper / (edition + '.md')).read_text(encoding='utf-8')
    figures = [paper / path for path in re.findall(r'!\[[^\n]*?\]\(([^)\n]+\.png)\)', md)]
    if len(figures) != len(set(figures)):
        raise ValueError('This exporter expects one occurrence of each source image.')
    with tempfile.TemporaryDirectory(dir=output) as scratch:
        work = Path(scratch)
        word_pdf = work / 'proof.pdf'
        app = DispatchEx('Word.Application')
        try:
            app.Visible = False
            app.DisplayAlerts = 0
            app.AutomationSecurity = 3
            doc = app.Documents.Open(str(paper / (edition + '.docx')), ReadOnly=True,
                                     ConfirmConversions=False, AddToRecentFiles=False)
            try:
                doc.Repaginate()
                doc.ExportAsFixedFormat(OutputFileName=str(word_pdf), ExportFormat=17,
                                        OpenAfterExport=False, OptimizeFor=0, Range=0, Item=0,
                                        IncludeDocProps=True, KeepIRM=False, CreateBookmarks=1,
                                        DocStructureTags=True, BitmapMissingFonts=False, UseISO19005_1=True)
            finally:
                doc.Close(0)
        finally:
            app.Quit(0)
        result = work / (edition + '.pdf')
        with pymupdf.open(word_pdf) as pdf:
            refs = list(dict.fromkeys(im[0] for page in pdf for im in page.get_images(full=True)))
            if len(refs) != len(figures):
                raise ValueError('Word image count differs from the edition’s Markdown.')
            for ref, source in zip(refs, figures, strict=True):
                if pdf.xref_get_key(ref, 'ColorSpace')[1] != '/DeviceRGB' or pdf.xref_get_key(ref, 'SMask')[0] != 'null':
                    raise ValueError('Unexpected Word image color space or mask.')
                pix = pymupdf.Pixmap(pdf, ref)
                old = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
                with Image.open(source) as image:
                    new = image.convert('RGB')
                preview = (512, 228)
                diff = ImageChops.difference(old.resize(preview, Image.Resampling.LANCZOS),
                                             new.resize(preview, Image.Resampling.LANCZOS))
                if max(ImageStat.Stat(diff).mean) >= 8:
                    raise ValueError(f'Embedded preview differs from {source.name}')
                for key, value in [('Width', new.width), ('Height', new.height), ('BitsPerComponent', 8)]:
                    pdf.xref_set_key(ref, key, str(value))
                pdf.update_stream(ref, new.tobytes(), compress=True)
            pdf.xref_set_key(pdf.pdf_catalog(), 'Lang', '(zh-CN)' if edition == 'Manuscript_ZH' else '(en-US)')
            pdf.save(result, garbage=3, deflate=True)
        with pymupdf.open(result) as pdf:
            refs = list(dict.fromkeys(im[0] for page in pdf for im in page.get_images()))
            for ref, source in zip(refs, figures, strict=True):
                with Image.open(source) as image:
                    if pymupdf.Pixmap(pdf, ref).samples != image.convert('RGB').tobytes():
                        raise ValueError(f'Final image mismatch: {source.name}')
            print(f'{edition}: {len(pdf)} pages, {len(figures)} original figure rasters verified.')
        result.replace(output / result.name)
    print(output / (edition + '.pdf'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', choices=EDITIONS, default='Preprint', nargs='?')
    export(parser.parse_args().edition)
