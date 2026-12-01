import io
import json
import os
from flask import Flask, render_template, request, jsonify, send_file
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from solver import get_default_data, generate_timetables, PERIOD_TIMINGS

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), "college_data.json")


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    data = get_default_data()
    save_data(data)
    return data


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


@app.route("/")
def index():
    data = load_data()
    grid, faculty_tt, warnings, days = generate_timetables(data)
    return render_template(
        "index.html",
        data=data,
        grid=grid,
        faculty_tt=faculty_tt,
        warnings=warnings,
        days=days,
        timings=PERIOD_TIMINGS
    )


@app.route("/api/data", methods=["GET"])
def api_get_data():
    return jsonify(load_data())


@app.route("/api/data", methods=["POST"])
def api_save_data():
    payload = request.get_json()
    if not payload:
        return jsonify({"status": "error", "message": "Invalid JSON"}), 400
    save_data(payload)
    grid, faculty_tt, warnings, days = generate_timetables(payload)
    return jsonify({
        "status": "ok",
        "grid": grid,
        "faculty_tt": faculty_tt,
        "warnings": warnings,
        "days": days
    })


@app.route("/api/reset", methods=["POST"])
def api_reset():
    data = get_default_data()
    save_data(data)
    return jsonify({"status": "ok", "data": data})


@app.route("/export/excel")
def export_excel():
    data = load_data()
    grid, faculty_tt, warnings, days = generate_timetables(data)

    wb = Workbook()
    wb.remove(wb.active)

    header_fill = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid")
    sub_header_fill = PatternFill(start_color="DBEAFE", end_color="DBEAFE", fill_type="solid")
    lab_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
    activity_fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    bold_font = Font(name="Calibri", size=10, bold=True)
    regular_font = Font(name="Calibri", size=9)
    thin_border = Border(
        left=Side(style="thin", color="94A3B8"),
        right=Side(style="thin", color="94A3B8"),
        top=Side(style="thin", color="94A3B8"),
        bottom=Side(style="thin", color="94A3B8"),
    )

    # 1. Generate Class-wise Sheets (I-IT-A, I-IT-B, II-IT-A, II-IT-B, III-IT-A, III-IT-B)
    for cls in data["classes"]:
        cid = cls["id"]
        ws = wb.create_sheet(title=cid[:30])

        ws.merge_cells("A1:H1")
        ws["A1"] = data["college_name"]
        ws["A1"].font = Font(name="Calibri", size=13, bold=True, color="1E3A8A")
        ws["A1"].alignment = Alignment(horizontal="center", vertical="center")

        ws.merge_cells("A2:H2")
        ws["A2"] = f"{data['department']} | {cls['name']} | {data['academic_year']}"
        ws["A2"].font = Font(name="Calibri", size=11, bold=True)
        ws["A2"].alignment = Alignment(horizontal="center", vertical="center")

        ws.merge_cells("A3:H3")
        ws["A3"] = f"Class Advisor: {cls.get('advisor', '-')}"
        ws["A3"].font = Font(name="Calibri", size=10, italic=True)
        ws["A3"].alignment = Alignment(horizontal="center", vertical="center")

        headers = ["Day / Period"] + [f"P{t['period']}\n({t['time']})" for t in PERIOD_TIMINGS]
        ws.append([])
        ws.append(headers)
        header_row = 5
        for col_idx in range(1, 9):
            cell = ws.cell(row=header_row, column=col_idx)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = thin_border
        ws.row_dimensions[header_row].height = 32

        c_grid = grid.get(cid, [])
        for d_idx, day_name in enumerate(days):
            row_num = header_row + 1 + d_idx
            day_cell = ws.cell(row=row_num, column=1, value=day_name)
            day_cell.fill = sub_header_fill
            day_cell.font = bold_font
            day_cell.alignment = Alignment(horizontal="center", vertical="center")
            day_cell.border = thin_border
            ws.row_dimensions[row_num].height = 46

            for p_idx in range(7):
                slot = c_grid[d_idx][p_idx]
                cell = ws.cell(row=row_num, column=p_idx + 2)
                if slot["type"] == "Free":
                    cell.value = "Library / Mentoring"
                else:
                    cell.value = f"{slot['code']} - {slot['name']}\n({slot['faculty_short']})"
                cell.font = bold_font if slot["type"] == "Lab" else regular_font
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                cell.border = thin_border
                if slot["type"] == "Lab":
                    cell.fill = lab_fill
                elif slot["type"] == "Activity":
                    cell.fill = activity_fill

        # Subject & Faculty Legend Table
        legend_start = header_row + len(days) + 2
        legend_headers = [
            (1, 1, "Course Code"),
            (2, 4, "Course Title (Dr. N.G.P. IT Curriculum)"),
            (5, 6, "Faculty In-Charge"),
            (7, 7, "Category"),
            (8, 8, "Hrs/Wk")
        ]
        for c1, c2, text in legend_headers:
            if c1 != c2:
                ws.merge_cells(start_row=legend_start, start_column=c1, end_row=legend_start, end_column=c2)
            cell = ws.cell(row=legend_start, column=c1, value=text)
            cell.font = bold_font
            cell.fill = sub_header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
        for col_idx in range(1, 9):
            ws.cell(row=legend_start, column=col_idx).border = thin_border

        curr = legend_start + 1
        faculty_lookup = {f["id"]: f"{f['name']} ({f['short']})" for f in data["faculty"]}
        for sub in [s for s in data["subjects"] if s["class_id"] == cid]:
            ws.cell(row=curr, column=1, value=sub["code"]).font = bold_font
            ws.merge_cells(start_row=curr, start_column=2, end_row=curr, end_column=4)
            ws.cell(row=curr, column=2, value=sub["name"]).font = regular_font
            ws.merge_cells(start_row=curr, start_column=5, end_row=curr, end_column=6)
            ws.cell(row=curr, column=5, value=faculty_lookup.get(sub["faculty_id"], sub["faculty_id"])).font = regular_font
            ws.cell(row=curr, column=7, value=sub["type"]).font = regular_font
            ws.cell(row=curr, column=8, value=sub["hours"]).font = regular_font
            for col_idx in range(1, 9):
                c = ws.cell(row=curr, column=col_idx)
                c.border = thin_border
                c.alignment = Alignment(horizontal="center" if col_idx in (1, 7, 8) else "left", vertical="center")
            curr += 1

        ws.column_dimensions["A"].width = 16
        for col_letter in ["B", "C", "D", "E", "F", "G", "H"]:
            ws.column_dimensions[col_letter].width = 22

    # 2. Generate Consolidated Faculty Workload Summary Sheet
    ws_fac = wb.create_sheet(title="Faculty_Workload")
    ws_fac.merge_cells("A1:E1")
    ws_fac["A1"] = f"{data['college_name']} - {data['department']} ({data['academic_year']})"
    ws_fac["A1"].font = Font(name="Calibri", size=12, bold=True, color="1E3A8A")
    ws_fac["A1"].alignment = Alignment(horizontal="center", vertical="center")

    fac_headers = ["Staff ID", "Faculty Name", "Initials", "Allocated Courses & Sections", "Total Periods/Wk"]
    ws_fac.append([])
    ws_fac.append(fac_headers)
    for col_idx in range(1, 6):
        c = ws_fac.cell(row=3, column=col_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = thin_border

    row_ptr = 4
    for fac in data["faculty"]:
        fid = fac["id"]
        assigned = [s for s in data["subjects"] if s["faculty_id"] == fid]
        total_hrs = sum(int(s["hours"]) for s in assigned)
        course_str = ", ".join(f"{s['code']} [{s['class_id']} - {s['type']}]" for s in assigned) or "-"
        ws_fac.cell(row=row_ptr, column=1, value=fid).font = bold_font
        ws_fac.cell(row=row_ptr, column=2, value=fac["name"]).font = regular_font
        ws_fac.cell(row=row_ptr, column=3, value=fac["short"]).font = bold_font
        ws_fac.cell(row=row_ptr, column=4, value=course_str).font = regular_font
        ws_fac.cell(row=row_ptr, column=5, value=total_hrs).font = bold_font
        for col_idx in range(1, 6):
            cell = ws_fac.cell(row=row_ptr, column=col_idx)
            cell.border = thin_border
            cell.alignment = Alignment(horizontal="center" if col_idx in (1, 3, 5) else "left", vertical="center", wrap_text=True)
        ws_fac.row_dimensions[row_ptr].height = 28
        row_ptr += 1

    ws_fac.column_dimensions["A"].width = 12
    ws_fac.column_dimensions["B"].width = 32
    ws_fac.column_dimensions["C"].width = 12
    ws_fac.column_dimensions["D"].width = 58
    ws_fac.column_dimensions["E"].width = 18

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return send_file(
        output,
        as_attachment=True,
        download_name="DrNGPIT_IT_Timetable_2026_27_Even.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
