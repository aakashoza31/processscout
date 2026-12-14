import math
import sand3d as s3d


def hinged_case():
    base_panel = base_panel_body()
    lid_panel = case_lid(base_panel, "lid_panel", x=-48, z=6, rx=90)
    return s3d.assembly("hinged_case", base_panel, lid_panel)


def case_lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid_panel = s3d.at(lid_panel_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", lid_panel, frame, kind="continuous")
    return lid_panel


def base_panel_body():
    case_panel_2 = case_panel("case_panel_2")
    case_panel_2 = s3d.transform(case_panel_2, x=3, y=0, z=3)
    return s3d.group("base_panel", case_panel_2)


def lid_panel_body(name):
    lid_panel_piece = case_panel(f"{name}_piece")
    lid_panel_piece = s3d.transform(lid_panel_piece, x=3.94, y=50.94, z=0, rx=90, rz=82.21)
    return s3d.group(name, lid_panel_piece)


def case_panel(name, w=102, d=70, t=6):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    recess_w = w - 20
    recess_d = d - 16
    recess_depth = 3
    recess = s3d.at(
        s3d.extrude("recess", s3d.rect(recess_w, recess_d, r=3), recess_depth),
        z=t / 2 - recess_depth,
    )
    s3d.cut(panel, recess)
    bore = s3d.at(s3d.cylinder("bore", 6, 30), x=w / 2, z=0, rx=90)
    s3d.cut(panel, bore)
    return panel
