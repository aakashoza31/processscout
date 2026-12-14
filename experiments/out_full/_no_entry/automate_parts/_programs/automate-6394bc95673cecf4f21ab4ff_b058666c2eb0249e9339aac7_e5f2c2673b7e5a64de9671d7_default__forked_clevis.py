import math

import sand3d as s3d


def forked_clevis_alone():
    b0 = forked_clevis_body()
    return s3d.assembly("forked_clevis_alone", b0)


def forked_clevis_body():
    return s3d.group(
        "forked_clevis_body",
        s3d.transform(forked_clevis("forked_clevis"), x=0, y=0, z=40.08, rx=0, ry=0, rz=0),
    )


def forked_clevis(
    name,
    w=25,
    d=25,
    h=80,
    stem=15,
    thickness=2.5,
    top_corner=6,
    upper_hole=20,
    lower_hole=10,
    upper_z=27.47,
    lower_z=-32.27,
    web_top=11.21,
    web_bottom=-22.82,
    shoulder_z=2.44,
    waist_z=-8.74,
):
    outline = clevis_outline(w, h, stem, top_corner, shoulder_z, waist_z, lower_z)
    cheek = s3d.extrude(name, outline, thickness, both=True)
    cheek = s3d.at(cheek, rx=90, y=(d - thickness) / 2)
    opposite = s3d.transform(s3d.copy(cheek), mirror="y")
    web = s3d.at(s3d.extrude("web", outline, d - 2 * thickness, both=True), rx=90)
    limit = s3d.at(
        s3d.extrude("web_limits", s3d.rect(w, d), web_top - web_bottom, both=True),
        z=(web_top + web_bottom) / 2,
    )
    web = s3d.intersect(web, limit)
    part = s3d.join(cheek, opposite, web)
    part = pin_bore(part, upper_hole, upper_z)
    part = pin_bore(part, lower_hole, lower_z)
    return part


def clevis_outline(w, h, stem, corner, shoulder_z, waist_z, lower_z):
    shoulder = (w - stem) / 2
    relief = 2 * shoulder
    angle = math.degrees(math.atan2(waist_z - shoulder_z, 2 * shoulder))
    return s3d.poly(
        [
            (-w / 2 + corner, h / 2),
            (w / 2 - corner, h / 2),
            s3d.arc((w / 2 - corner, h / 2 - corner), corner, 90, 0),
            (w / 2, shoulder_z),
            s3d.arc((stem / 2, shoulder_z), shoulder, 0, angle),
            s3d.arc((stem / 2 + relief, waist_z), relief, angle + 180, 180),
            (stem / 2, lower_z),
            s3d.arc((0, lower_z), stem / 2, 0, -180),
            (-stem / 2, waist_z),
            s3d.arc((-stem / 2 - relief, waist_z), relief, 0, -angle),
            s3d.arc((-stem / 2, shoulder_z), shoulder, 180 - angle, 180),
            (-w / 2, h / 2 - corner),
            s3d.arc((-w / 2 + corner, h / 2 - corner), corner, 180, 90),
        ]
    )


def pin_bore(part, diameter, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
