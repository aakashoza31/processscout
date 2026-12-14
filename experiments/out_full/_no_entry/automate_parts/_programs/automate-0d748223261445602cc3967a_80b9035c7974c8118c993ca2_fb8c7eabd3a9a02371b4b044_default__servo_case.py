import math

import sand3d as s3d


def servo_case_alone():
    b0 = servo_case_body()
    return s3d.assembly("servo_case_alone", b0)


def servo_case_body():
    return s3d.group(
        "servo_case_body",
        s3d.transform(servo_case("servo_case"), x=0, y=0, z=19.15, rx=0, ry=0, rz=0),
    )


def servo_case(
    name,
    width=55.5,
    depth=20,
    height=38.1,
    body_width=40.3,
    ear_thickness=2.5,
    ear_z=8.8,
    lid_z=17.05,
    boss_x=-10.25,
    hole_d=5,
    edge_r=0.75,
    seam_x=2.5,
):
    bottom = -height / 2
    shoulder = lid_z - 1
    nose = shoulder - 2
    outline = s3d.poly(
        [
            (-body_width / 2, bottom),
            (body_width / 2, bottom),
            (body_width / 2, nose),
            (0, shoulder),
            (-body_width / 2, shoulder),
        ]
    )
    case = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    s3d.fillet(case, edge_r)
    ears = mounting_ears(width, depth, ear_z, ear_thickness, hole_d)
    lid = lid_cover(body_width, depth - 2 * edge_r, shoulder, lid_z, seam_x, edge_r)
    boss = s3d.at(s3d.cone("boss_bevel", 13.71, 1.5, d2=10), x=boss_x, z=lid_z)
    cap = s3d.at(s3d.cylinder("boss_cap", 10, height / 2 - lid_z - 1.5), x=boss_x, z=lid_z + 1.5)
    rib_profile = s3d.poly(
        [
            (body_width / 2, ear_z + ear_thickness / 2),
            (width / 2 - 3.5, ear_z + ear_thickness / 2),
            (width / 2 - 4.5, ear_z + ear_thickness / 2 + 1),
            (body_width / 2, ear_z + ear_thickness / 2 + 2),
        ]
    )
    rib = s3d.at(s3d.extrude("ear_rib", rib_profile, 1.5, both=True), rx=90)
    twin = s3d.transform(s3d.copy(rib), mirror="x")
    return s3d.join(case, ears, lid, boss, cap, rib, twin)


def mounting_ears(width, depth, z, thickness, hole_d):
    ears = s3d.at(s3d.extrude("mounting_ears", s3d.rect(width, depth), thickness, both=True), z=z)
    s3d.hole(
        ears,
        hole_d,
        csk=(hole_d + 0.6, 90),
        on=s3d.grid(2, 2, width - 7, depth / 2, on=s3d.Frame((0, 0, z + thickness / 2))),
    )
    return ears


def lid_cover(width, depth, shoulder, top, seam, radius):
    profile = s3d.poly(
        [
            (-width / 2 + radius, shoulder),
            (-width / 2 + radius, top),
            (width / 2 - 6.75, top),
            (width / 2 - 4.75, top - 2.4),
            (0, shoulder),
        ]
    )
    lid = s3d.at(s3d.extrude("lid", profile, depth, both=True), rx=90)
    s3d.fillet(lid, radius / 2)
    outer = 3
    inner = outer - 1
    groove = s3d.poly(
        [
            (seam - 0.5, -depth / 2),
            (seam - 0.5, -outer),
            s3d.arc(center=(seam - 0.5, 0), r=outer, start=270, end=90),
            (seam - 0.5, depth / 2),
            (seam + 0.5, depth / 2),
            (seam + 0.5, inner),
            s3d.arc(center=(seam + 0.5, 0), r=inner, start=90, end=270),
            (seam + 0.5, -depth / 2),
        ]
    )
    s3d.pocket(lid, groove, depth=top - shoulder, on=s3d.Frame((0, 0, top)))
    return lid
