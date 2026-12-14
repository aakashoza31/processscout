import sand3d as s3d
import math


def storage_case():
    case_base = case_base_body()
    sliding_cover = cover(case_base, "sliding_cover", x=-0.03, y=0.03, z=64.79)
    return s3d.assembly("storage_case", case_base, sliding_cover)


def cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_cover = s3d.at(sliding_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_cover, frame, kind="prismatic", range=(-57.8, 0))
    return sliding_cover


def case_base_body():
    case_half_1 = s3d.transform(case_half("case_base_piece"), z=32.98)
    return s3d.group("case_base", case_half_1)


def sliding_cover_body(name):
    sliding_cover_piece = s3d.transform(case_half(f"{name}_piece"), z=26)
    return s3d.group(name, sliding_cover_piece)


def case_half(
    name,
    w=100,
    d=150,
    h=66,
    t=2,
    corner=10.1,
    floor_z=-28,
    inner_radius=7,
    foot_d=4,
    foot_inset=3.5,
):
    top = h / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner), top - floor_z), z=floor_z)
    body = s3d.chamfer(body, foot_inset, edges="bottom")
    body = hollow_floor(body, w, d, t, corner, floor_z, top, inner_radius)
    foot = peripheral_foot(w, d, corner, foot_d, foot_inset, -h / 2, floor_z)
    return s3d.join(body, foot)


def hollow_floor(body, w, d, t, corner, floor_z, top, radius):
    tool = s3d.at(
        s3d.extrude("cavity", s3d.rect(w - 2 * t, d - 2 * t, r=corner - t), top - floor_z),
        z=floor_z + t,
    )
    tool = s3d.fillet(tool, radius, edges="bottom")
    return s3d.cut(body, tool)


def peripheral_foot(w, d, corner, diameter, inset, bottom, floor_z):
    foot = s3d.at(
        s3d.extrude(
            "foot",
            s3d.rect(w - 2 * inset + diameter, d - 2 * inset + diameter, r=corner - inset + diameter / 2),
            floor_z - bottom,
        ),
        z=bottom,
    )
    foot = s3d.shell(foot, diameter, open="top bottom")
    return s3d.fillet(foot, diameter / 2 - 0.1, edges="all")
