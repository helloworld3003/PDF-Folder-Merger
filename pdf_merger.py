import PyPDF2
import os
def pdf_merge(pdf_list, output):
    merger = PyPDF2.PdfMerger()
    if not pdf_list:
        print("No PDF files found!")
        return
    for pdf in pdf_list:
        merger.append(pdf)
        print(f"Added: {pdf}")
    with open(output, 'wb') as out_file:
        merger.write(out_file) 
    # merger.close() automatically called here

list_of_pdfs = [f for f in os.listdir(os.getcwd()) if f.endswith('.pdf') and f!=f'merged_{os.path.basename(os.getcwd())}.pdf']
print(f"Found {len(list_of_pdfs)} PDF files to merge.")
pdf_merge(list_of_pdfs, f'merged_{os.path.basename(os.getcwd())}.pdf')