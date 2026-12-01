import random
import copy

DAYS_6 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
DAYS_5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

PERIOD_TIMINGS = [
    {"period": 1, "time": "08:45 - 09:35"},
    {"period": 2, "time": "09:35 - 10:25"},
    {"period": 3, "time": "10:45 - 11:35"},
    {"period": 4, "time": "11:35 - 12:25"},
    {"period": 5, "time": "01:15 - 02:05"},
    {"period": 6, "time": "02:05 - 02:55"},
    {"period": 7, "time": "02:55 - 03:45"},
]


def get_default_data():
    """Dr. N.G.P. Institute of Technology - Dept of IT (2026-2027 EVEN SEM) Allocation."""
    return {
    "college_name": "Dr.N.G.P. Institute of Technology (An Autonomous Institution)",
    "department": "Department of Information Technology",
    "academic_year": "2026 - 2027 (EVEN SEMESTER)",
    "working_days": 6,
    "classes": [
        {
            "id": "I-IT-A",
            "name": "I Year B.Tech IT - Section A (Sem II)",
            "advisor": "Mr. M. Kumaresan"
        },
        {
            "id": "I-IT-B",
            "name": "I Year B.Tech IT - Section B (Sem II)",
            "advisor": "Ms. S. Suganya"
        },
        {
            "id": "II-IT-A",
            "name": "II Year B.Tech IT - Section A (Sem IV)",
            "advisor": "Ms. M. Kavitha"
        },
        {
            "id": "II-IT-B",
            "name": "II Year B.Tech IT - Section B (Sem IV)",
            "advisor": "Dr. N. S. Kavitha"
        },
        {
            "id": "III-IT-A",
            "name": "III Year B.Tech IT - Section A (Sem VI)",
            "advisor": "Mrs. R. K. Shanmugha Priya"
        },
        {
            "id": "III-IT-B",
            "name": "III Year B.Tech IT - Section B (Sem VI)",
            "advisor": "Dr. K. Kavitha"
        }
    ],
    "faculty": [
        {
            "id": "F01",
            "name": "Ms. S. Mohanapriya",
            "short": "SM"
        },
        {
            "id": "F02",
            "name": "Dr. R. Dhivya",
            "short": "RD"
        },
        {
            "id": "F03",
            "name": "Mr. Dinesh Kumar (AP(SS)/Maths)",
            "short": "DK"
        },
        {
            "id": "F04",
            "name": "Dr. R. Sudha",
            "short": "RS"
        },
        {
            "id": "F05",
            "name": "Ms. M. Kavitha",
            "short": "MK"
        },
        {
            "id": "F06",
            "name": "Dr. N. S. Kavitha",
            "short": "NSK"
        },
        {
            "id": "F07",
            "name": "Dr. K. Kavitha",
            "short": "KK"
        },
        {
            "id": "F08",
            "name": "Dr. T. Rajkumar",
            "short": "TR"
        },
        {
            "id": "F09",
            "name": "Ms. R. Ramya",
            "short": "RR"
        },
        {
            "id": "F10",
            "name": "Dr. A. Kavitha",
            "short": "AK"
        },
        {
            "id": "F11",
            "name": "Mr. R. Karthikeyan (AP(SS)/MECH)",
            "short": "RK"
        },
        {
            "id": "F12",
            "name": "Mr. S. Rajkumar (AP(SS)/MECH)",
            "short": "SR"
        },
        {
            "id": "F13",
            "name": "Ms. R. Sri Roshini (AP/BME)",
            "short": "RSR"
        },
        {
            "id": "F14",
            "name": "Ms. Indhu",
            "short": "IND"
        },
        {
            "id": "F15",
            "name": "Mr. Sujanth",
            "short": "SUJ"
        },
        {
            "id": "F16",
            "name": "Mrs. R. K. Shanmugha Priya",
            "short": "RKSP"
        },
        {
            "id": "F17",
            "name": "Dr. P. Poovizhi",
            "short": "PP"
        },
        {
            "id": "F18",
            "name": "Mr. T. Vijayakumar",
            "short": "TV"
        },
        {
            "id": "F19",
            "name": "Mr. P. Rajasekaran",
            "short": "PR"
        },
        {
            "id": "F20",
            "name": "Dr. M. Krishnamoorthi",
            "short": "MKM"
        },
        {
            "id": "F21",
            "name": "Ms. R. Rathiya",
            "short": "RRA"
        },
        {
            "id": "F22",
            "name": "Dr. B. Sharmila",
            "short": "BS"
        },
        {
            "id": "F23",
            "name": "Mr. M. Kumaresan",
            "short": "MKU"
        },
        {
            "id": "F24",
            "name": "Ms. Lavanya",
            "short": "LAV"
        },
        {
            "id": "F25",
            "name": "Ms. N. Celin",
            "short": "NC"
        },
        {
            "id": "F26",
            "name": "Ms. Sowmiya N",
            "short": "SN"
        },
        {
            "id": "F27",
            "name": "Ms. S. Suganya",
            "short": "SS"
        }
    ],
    "labs": [
        {
            "id": "LAB1",
            "name": "IT Lab 1 - Data Structures & Java Lab"
        },
        {
            "id": "LAB2",
            "name": "IT Lab 2 - DBMS & Web Essentials Lab"
        },
        {
            "id": "LAB3",
            "name": "IT Lab 3 - Cloud, FOSS & Full Stack Lab"
        },
        {
            "id": "LAB4",
            "name": "IT Lab 4 - IoT & Project Lab"
        }
    ],
    "subjects": [
        {
            "class_id": "I-IT-A",
            "code": "26UITC01",
            "name": "Digital System and Computer Organization",
            "type": "Theory",
            "hours": 4,
            "faculty_id": "F23",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-A",
            "code": "26UITC02",
            "name": "Object Oriented Programming Using Java",
            "type": "Theory",
            "hours": 4,
            "faculty_id": "F01",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-A",
            "code": "26UIT201",
            "name": "Web Essentials (Theory)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F26",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-A",
            "code": "26UICC01",
            "name": "Design Thinking",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F25",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-A",
            "code": "26UITC03",
            "name": "Object Oriented Programming Using Java Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F01",
            "lab_id": "LAB1"
        },
        {
            "class_id": "I-IT-A",
            "code": "26UIT201L",
            "name": "Web Essentials Laboratory",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F26",
            "lab_id": "LAB2"
        },
        {
            "class_id": "I-IT-B",
            "code": "26UITC01",
            "name": "Digital System and Computer Organization",
            "type": "Theory",
            "hours": 4,
            "faculty_id": "F27",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-B",
            "code": "26UITC02",
            "name": "Object Oriented Programming Using Java",
            "type": "Theory",
            "hours": 4,
            "faculty_id": "F24",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-B",
            "code": "26UIT201",
            "name": "Web Essentials (Theory)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F18",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-B",
            "code": "26UICC01",
            "name": "Design Thinking",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F27",
            "lab_id": ""
        },
        {
            "class_id": "I-IT-B",
            "code": "26UITC03",
            "name": "Object Oriented Programming Using Java Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F24",
            "lab_id": "LAB1"
        },
        {
            "class_id": "I-IT-B",
            "code": "26UIT201L",
            "name": "Web Essentials Laboratory",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F27",
            "lab_id": "LAB2"
        },
        {
            "class_id": "II-IT-A",
            "code": "22UMA402",
            "name": "Probability and Statistics",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F03",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UIT401",
            "name": "Data Structures and Algorithms - II",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F21",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UCS402",
            "name": "Database Management Systems",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F10",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UCB402",
            "name": "Principles of Operating Systems",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F07",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UIT402",
            "name": "Agile Methodologies and UML (Theory)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F05",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UME4OE",
            "name": "Open Elective - II (MECH)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F11",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UOC402",
            "name": "Biology for Engineers (One Credit)",
            "type": "Activity",
            "hours": 1,
            "faculty_id": "F13",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UGE401",
            "name": "Integrated Aptitude Skills - I",
            "type": "Activity",
            "hours": 3,
            "faculty_id": "F14",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-A",
            "code": "22UIT403",
            "name": "Data Structures and Algorithms - II Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F21",
            "lab_id": "LAB1"
        },
        {
            "class_id": "II-IT-A",
            "code": "22UCS406",
            "name": "Database Management Systems Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F10",
            "lab_id": "LAB2"
        },
        {
            "class_id": "II-IT-A",
            "code": "22UIT402L",
            "name": "Agile Methodologies and UML Lab",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F05",
            "lab_id": "LAB3"
        },
        {
            "class_id": "II-IT-A",
            "code": "22UIT404",
            "name": "Mini Project - I",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F01",
            "lab_id": "LAB4"
        },
        {
            "class_id": "II-IT-B",
            "code": "22UMA402",
            "name": "Probability and Statistics",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F04",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UIT401",
            "name": "Data Structures and Algorithms - II",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F02",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UCS402",
            "name": "Database Management Systems",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F09",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UCB402",
            "name": "Principles of Operating Systems",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F08",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UIT402",
            "name": "Agile Methodologies and UML (Theory)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F06",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UME4OE",
            "name": "Open Elective - II (MECH)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F12",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UOC402",
            "name": "Biology for Engineers (One Credit)",
            "type": "Activity",
            "hours": 1,
            "faculty_id": "F13",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UGE401",
            "name": "Integrated Aptitude Skills - I",
            "type": "Activity",
            "hours": 3,
            "faculty_id": "F15",
            "lab_id": ""
        },
        {
            "class_id": "II-IT-B",
            "code": "22UIT403",
            "name": "Data Structures and Algorithms - II Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F02",
            "lab_id": "LAB1"
        },
        {
            "class_id": "II-IT-B",
            "code": "22UCS406",
            "name": "Database Management Systems Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F09",
            "lab_id": "LAB2"
        },
        {
            "class_id": "II-IT-B",
            "code": "22UIT402L",
            "name": "Agile Methodologies and UML Lab",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F06",
            "lab_id": "LAB3"
        },
        {
            "class_id": "II-IT-B",
            "code": "22UIT404",
            "name": "Mini Project - I",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F02",
            "lab_id": "LAB4"
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT601",
            "name": "Full Stack Web Development",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F16",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT602",
            "name": "Cloud Computing and Virtualization",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F08",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT603",
            "name": "Information Security",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F18",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT604",
            "name": "Machine Learning",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F19",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT910",
            "name": "Wireless and Mobile Communication (PE-II)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F17",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT605",
            "name": "IoT Technologies (Theory)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F25",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT606",
            "name": "Full Stack Web Development Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F16",
            "lab_id": "LAB2"
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT607",
            "name": "FOSS and Cloud Computing Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F08",
            "lab_id": "LAB3"
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT605L",
            "name": "IoT Technologies Lab",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F25",
            "lab_id": "LAB4"
        },
        {
            "class_id": "III-IT-A",
            "code": "22UIT608",
            "name": "Mini Project - II",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F26",
            "lab_id": "LAB4"
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT601",
            "name": "Full Stack Web Development",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F07",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT602",
            "name": "Cloud Computing and Virtualization",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F17",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT603",
            "name": "Information Security",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F09",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT604",
            "name": "Machine Learning",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F20",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT910",
            "name": "Wireless and Mobile Communication (PE-II)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F10",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT907",
            "name": "Human Computer Interface (PE)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F19",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT605",
            "name": "IoT Technologies (Theory)",
            "type": "Theory",
            "hours": 3,
            "faculty_id": "F22",
            "lab_id": ""
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT606",
            "name": "Full Stack Web Development Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F07",
            "lab_id": "LAB2"
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT607",
            "name": "FOSS and Cloud Computing Lab",
            "type": "Lab",
            "hours": 3,
            "faculty_id": "F17",
            "lab_id": "LAB3"
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT605L",
            "name": "IoT Technologies Lab",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F22",
            "lab_id": "LAB4"
        },
        {
            "class_id": "III-IT-B",
            "code": "22UIT608",
            "name": "Mini Project - II",
            "type": "Lab",
            "hours": 2,
            "faculty_id": "F22",
            "lab_id": "LAB4"
        }
    ]
}


def generate_timetables(data):
    """
    Generates clash-free timetables for all classes simultaneously.
    Supports both 3-period practical blocks and 2-period integrated/mini-project lab blocks.
    Returns (timetables_dict, faculty_timetables_dict, warnings_list, days_list)
    """
    days = DAYS_6 if int(data.get("working_days", 6)) == 6 else DAYS_5
    num_days = len(days)
    periods_per_day = 7

    classes = data["classes"]
    subjects = data["subjects"]
    faculty_map = {f["id"]: f for f in data["faculty"]}
    lab_map = {l["id"]: l for l in data["labs"]}

    best_result = None
    best_unplaced = 9999

    # 3-hour continuous lab blocks (Periods 2-4 or 5-7) & 2-hour continuous blocks (Periods 3-4, 5-6, 6-7, 1-2)
    blocks_3hr = [[4, 5, 6], [1, 2, 3]]
    blocks_2hr = [[5, 6], [4, 5], [2, 3], [0, 1]]

    for attempt in range(60):
        grid = {
            c["id"]: [[None for _ in range(periods_per_day)] for _ in range(num_days)]
            for c in classes
        }
        faculty_busy = set()
        lab_busy = set()
        unplaced = []

        # Step 1: Schedule LABS first (3-hr blocks first, then 2-hr blocks)
        lab_subjects = [s for s in subjects if s["type"] == "Lab"]
        lab_subjects.sort(key=lambda x: int(x["hours"]), reverse=True)

        for sub in lab_subjects:
            cid = sub["class_id"]
            if cid not in grid:
                continue
            fid = sub["faculty_id"]
            lid = sub.get("lab_id", "")
            hrs = int(sub["hours"])

            # Split hours into continuous chunks of 3 or 2
            chunks = []
            rem = hrs
            while rem > 0:
                if rem >= 3:
                    chunks.append(3)
                    rem -= 3
                elif rem == 2:
                    chunks.append(2)
                    rem -= 2
                else:
                    chunks.append(1)
                    rem -= 1

            for chunk_len in chunks:
                placed = False
                day_order = list(range(num_days))
                random.shuffle(day_order)
                day_order.sort(
                    key=lambda d: sum(
                        1 for p in range(periods_per_day)
                        if grid[cid][d][p] and grid[cid][d][p]["type"] == "Lab"
                    )
                )

                candidate_blocks = blocks_3hr if chunk_len == 3 else (blocks_2hr if chunk_len == 2 else [[p] for p in range(periods_per_day)])

                for d in day_order:
                    block_order = copy.deepcopy(candidate_blocks)
                    random.shuffle(block_order)
                    for blk in block_order:
                        if all(grid[cid][d][p] is None for p in blk):
                            if all((fid, d, p) not in faculty_busy for p in blk):
                                if not lid or all((lid, d, p) not in lab_busy for p in blk):
                                    for p in blk:
                                        grid[cid][d][p] = {
                                            "code": sub["code"],
                                            "name": sub["name"],
                                            "type": "Lab",
                                            "faculty_id": fid,
                                            "faculty_name": faculty_map.get(fid, {}).get("name", fid),
                                            "faculty_short": faculty_map.get(fid, {}).get("short", fid),
                                            "lab_name": lab_map.get(lid, {}).get("name", "")
                                        }
                                        faculty_busy.add((fid, d, p))
                                        if lid:
                                            lab_busy.add((lid, d, p))
                                    placed = True
                                    break
                    if placed:
                        break
                if not placed:
                    unplaced.append(f"{cid}: {sub['code']} ({sub['name']}) - {chunk_len}hr Lab block")

        # Step 2: Schedule THEORY & ACTIVITY periods (1 period each)
        theory_subjects = [s for s in subjects if s["type"] != "Lab"]
        theory_subjects.sort(key=lambda x: int(x["hours"]), reverse=True)

        for sub in theory_subjects:
            cid = sub["class_id"]
            if cid not in grid:
                continue
            fid = sub["faculty_id"]
            hours_needed = int(sub["hours"])

            for _ in range(hours_needed):
                placed = False
                candidates = []
                for d in range(num_days):
                    same_sub_today = sum(
                        1 for p in range(periods_per_day)
                        if grid[cid][d][p] and grid[cid][d][p]["code"] == sub["code"]
                    )
                    for p in range(periods_per_day):
                        if grid[cid][d][p] is not None:
                            continue
                        if (fid, d, p) in faculty_busy:
                            continue
                        penalty = same_sub_today * 12
                        if p >= 5:
                            penalty += 1
                        candidates.append((penalty + random.random(), d, p))

                candidates.sort(key=lambda x: x[0])
                if candidates:
                    _, best_d, best_p = candidates[0]
                    grid[cid][best_d][best_p] = {
                        "code": sub["code"],
                        "name": sub["name"],
                        "type": sub["type"],
                        "faculty_id": fid,
                        "faculty_name": faculty_map.get(fid, {}).get("name", fid),
                        "faculty_short": faculty_map.get(fid, {}).get("short", fid),
                        "lab_name": ""
                    }
                    faculty_busy.add((fid, best_d, best_p))
                    placed = True

                if not placed:
                    unplaced.append(f"{cid}: {sub['code']} ({sub['name']}) - 1 hr")

        # Fill remaining empty slots with Library / Mentoring
        for cid in grid:
            for d in range(num_days):
                for p in range(periods_per_day):
                    if grid[cid][d][p] is None:
                        grid[cid][d][p] = {
                            "code": "LIB/MENT",
                            "name": "Library / Mentoring",
                            "type": "Free",
                            "faculty_id": "",
                            "faculty_name": "-",
                            "faculty_short": "-",
                            "lab_name": ""
                        }

        if len(unplaced) < best_unplaced:
            best_unplaced = len(unplaced)
            best_result = (grid, unplaced, days)
            if best_unplaced == 0:
                break

    grid, unplaced, days = best_result

    # Build individual Faculty Timetables
    faculty_tt = {}
    for f in data["faculty"]:
        fid = f["id"]
        f_grid = [[None for _ in range(periods_per_day)] for _ in range(len(days))]
        for cid, c_grid in grid.items():
            for d in range(len(days)):
                for p in range(periods_per_day):
                    slot = c_grid[d][p]
                    if slot and slot["faculty_id"] == fid:
                        f_grid[d][p] = {
                            "class_id": cid,
                            "code": slot["code"],
                            "name": slot["name"],
                            "type": slot["type"],
                            "lab_name": slot["lab_name"]
                        }
        faculty_tt[fid] = {
            "info": f,
            "grid": f_grid
        }

    return grid, faculty_tt, unplaced, days
