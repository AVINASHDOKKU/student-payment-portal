
import streamlit as st
import fitz  # PyMuPDF
from datetime import datetime
from utils.parser import load_pricing

st.title("Student Payment Portal")

pricing_type = st.selectbox("Select Pricing Type", ["Onshore", "Offshore"])
pricing_data = load_pricing(pricing_type)

st.subheader(f"{pricing_type} Pricing Table")
st.table(pricing_data)

def export_to_pdf(onshore_data, offshore_data):
    doc = fitz.open()
    def add_table(title, data):
        page = doc.new_page()
        y = 50
        x = [50, 210, 270, 340, 420, 500]
        headers = ["Course Name", "Code", "Duration", "Tuition Fee", "Material Fee", "Total Fee"]
        page.insert_text((50, y), title, fontsize=14)
        y += 30
        for i, h in enumerate(headers):
            page.insert_text((x[i], y), h, fontsize=10, fill=(0, 0, 1))
        y += 20
        for course in data:
            row = [
                course["course_name"], course["code"], course["duration"],
                f"${course['tuition_fee']}", f"${course['material_fee']}", f"${course['total_fee']}"
            ]
            for i, cell in enumerate(row):
                page.insert_text((x[i], y), str(cell), fontsize=9)
            y += 18
            if y > 750:
                page = doc.new_page()
                y = 50

    add_table("Onshore Pricing", onshore_data)
    add_table("Offshore Pricing", offshore_data)
    filename = f"course_pricing_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    doc.save(filename)
    doc.close()
    return filename

if st.button("Export Pricing to PDF"):
    onshore_data = load_pricing("Onshore")
    offshore_data = load_pricing("Offshore")
    pdf_file = export_to_pdf(onshore_data, offshore_data)
    st.success(f"PDF exported: {pdf_file}")
    with open(pdf_file, "rb") as f:
        st.download_button("Download PDF", f, file_name=pdf_file)
