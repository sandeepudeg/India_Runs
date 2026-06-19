import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_text_from_pptx(pptx_path):
    if not os.path.exists(pptx_path):
        print(f"File not found: {pptx_path}")
        return

    text_runs = []
    with zipfile.ZipFile(pptx_path, 'r') as zip_ref:
        for item in zip_ref.namelist():
            if item.startswith('ppt/slides/slide') and item.endswith('.xml'):
                slide_num = int(item.replace('ppt/slides/slide', '').replace('.xml', ''))
                xml_content = zip_ref.read(item)
                root = ET.fromstring(xml_content)
                
                # The namespace for text elements in PPTX
                ns = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
                
                slide_text = []
                for node in root.findall('.//a:t', ns):
                    if node.text:
                        slide_text.append(node.text)
                
                text_runs.append((slide_num, " ".join(slide_text)))
                
    text_runs.sort(key=lambda x: x[0])
    for slide_num, text in text_runs:
        print(f"--- Slide {slide_num} ---")
        print(text)
        print()

if __name__ == "__main__":
    extract_text_from_pptx(r"D:\Learning\Self_learning\Hack2Skills\India_Runs\Idea Submission Template _ Redrob.pptx")
