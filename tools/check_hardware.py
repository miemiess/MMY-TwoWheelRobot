"""Check the published V1.2 files with Python 3.9+. Does not run EDA checks."""

import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote
import zipfile

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware/pcb/mini-replica/MMY-TwoWheelRobot"
MAIN, IMU = "01-Main", "02-IMU"
QTY = ("工程数量", "屏无上拉", "无屏")
MANUAL = {(MAIN, d) for d in ("H2", "U1", "U5", "SW1")}
DNP = {(MAIN, d) for d in ("D3", "D4", "R19", "R26")} | {(IMU, "R7")}
PULLUPS = {(MAIN, "R31"), (MAIN, "R32")}
OPTIONAL = {(MAIN, "J1")}


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def read_csv(filename):
    with (HW / filename).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def amounts(row):
    return tuple(int(row[col]) for col in QTY)


def check_export():
    data = json.loads((HW / "checks.json").read_text(encoding="utf-8"))
    package = HW / "MMY-TwoWheelRobot.epro2"
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    check(digest == data["archiveSHA256"], "EDA export and checks.json differ")
    with zipfile.ZipFile(package) as archive:
        check(archive.testzip() is None, "corrupt EDA archive")
    check([len(b["pages"]) for b in data["boardMap"]] == [9, 1, 8, 8, 2], "board map")
    for board in (MAIN, IMU):
        result = data["checks"][board]
        drc = result["DRC"]
        check(drc["state"] == "passed" and drc["totalCount"] == drc["failedItems"] == 0
              and not drc["violations"], f"{board} saved DRC")
        check(not result["ratlines"] and not result["netDifferences"], f"{board} nets")
    main = data["checks"][MAIN]["keyPins"]
    imu = data["checks"][IMU]["keyPins"]
    check([main["J1"][k] for k in "1234"] == ["GND", "+3V3", "OLED_SCL", "OLED_SDA"], "J1")
    check([main["U6"][k] for k in ("24", "25", "26")] == ["OLED_SCL", "OLED_SDA", ""], "U6")
    for ref, signal in (("R31", "OLED_SCL"), ("R32", "OLED_SDA")):
        record = data["checks"][MAIN]["reservedPullups"][ref]
        check(record["addIntoBOM"] is False and record["convertToPCB"] is True, ref)
        pads = record["pads"]
        check(len(pads) == 2 and all(p["layer"] == 2 for p in pads), f"{ref} pads")
        check({p["number"]: p["net"] for p in pads} == main[ref] ==
              {"1": "+3V3", "2": signal}, f"{ref} nets")
    check(all(main["IMU"][k] == imu["H1"][k] for k in "123456"), "IMU pins 1 to 6")
    check(main["IMU"]["8"] == "GND" and imu["H1"]["8"] == "H_INT2"
          and set(imu["R7"].values()) == {"H_INT2", "INT2"}, "IMU pin 8 isolation")
    return data["checks"]


def check_bom(results):
    entries = read_csv("BOM-V1.2.csv")
    parts = {(row["板号"], row["位号"]): row for row in entries}
    check(len(parts) == len(entries) == 128, "missing or duplicate reference designators")
    for key, row in parts.items():
        cat, expected = "装配", (1, 1, 1)
        if key in MANUAL:
            cat, expected = "手工接线", (0, 0, 0)
        elif key in DNP:
            cat, expected = "不焊", (0, 0, 0)
        elif key in PULLUPS:
            cat, expected = "不焊", (0, 1, 0)
            check(row["立创编号"] == "C25900" and row["封装"] == "R0402", f"{key} pull-up")
        elif key in OPTIONAL:
            cat, expected = "屏幕选配", (1, 1, 0)
        check(row["类别"] == cat and amounts(row) == expected, f"{key} population")
        if any(expected):
            check(re.fullmatch(r"C[0-9]+", row["立创编号"]), f"{key} part number")
    check(MANUAL | DNP | PULLUPS | OPTIONAL | {(MAIN, "R7")} <= parts.keys(), "critical parts")
    for board, total in [(MAIN, (100, 102, 99)), (IMU, (17, 17, 17))]:
        rows = [row for (b, _), row in parts.items() if b == board]
        check(len(rows) == results[board]["components"], f"{board} saved count")
        check(tuple(map(sum, zip(*map(amounts, rows)))) == total, f"{board} quantities")
        excluded = sorted(row["位号"] for row in rows if amounts(row)[0] == 0)
        check(excluded == results[board]["excludedFromBom"], f"{board} excluded positions")
        fitted = {row["位号"]: row["立创编号"] for row in rows if amounts(row)[0]}
        exported = {}
        for row in read_csv(f"BOM-{board}.csv"):
            refs = [v.strip() for v in row["Designator"].split(",")]
            check(len(refs) == int(row["Quantity"]), f"{board} count for {refs}")
            for ref in refs:
                check(ref not in exported, f"{board} duplicate {ref}")
                exported[ref] = row["Supplier Part"]
        check(exported == fitted and len(exported) == results[board]["defaultFittedCount"],
              f"{board} default BOM vs EDA")
        print(f"{board}: {len(rows)} positions, fitted {total}")

    seen = set()
    for row in read_csv("BOM-IMU-and-OLED.csv"):
        board = row["板号"]
        if board == "配套":
            check(amounts(row) == (1, 1, 0), row["位号"])
            continue
        keys = [(board, d.strip()) for d in row["位号"].split(",")]
        check(int(row["单套位号数"]) == len(keys), f"{keys} quantity")
        for key in keys:
            check(key not in seen and key in parts, f"{key} duplicate or absent")
            check(parts[key]["立创编号"] == row["立创编号"], f"{key} part mismatch")
            seen.add(key)
        totals = tuple(sum(int(parts[k][column]) for k in keys) for column in QTY)
        check(totals == amounts(row), f"{keys} incremental BOM")
    expected = {key for key in parts if key[0] == IMU} | OPTIONAL | PULLUPS | {(MAIN, "C43"), (MAIN, "C44")}
    check(seen == expected, "incremental BOM scope")


def check_links():
    pages = [ROOT / "README.md", *(ROOT / "docs").glob("*.md"),
             *(ROOT / "firmware").glob("*/README.md"), *HW.glob("*.md")]
    for page in pages:
        for link in re.findall(r"\]\(([^)\n]+)\)", page.read_text(encoding="utf-8")):
            if link.startswith(("https://", "http://", "#")):
                continue
            path = (page.parent / unquote(link.split("#")[0])).resolve()
            check(ROOT in path.parents and path.exists(), f"{page.name} -> {link}")


if __name__ == "__main__":
    check_bom(check_export())
    check_links()
    print("PASS: saved checks, archive, BOM profiles, local Markdown links")
