import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=113.7, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, w=189.74, depth=145.48, h=227.4, t=4.32, hole_d=21.59):
    sheet = bent_sheet(name, w, h, t)
    trim = s3d.extrude(
        "trim",
        s3d.poly([(-w / 2, h / 2), (-w / 2 + 12, h / 2), (w / 2, 10), (w / 2, h), (-w / 2, h)]),
        depth * 2,
        both=True,
    )
    sheet = s3d.cut(sheet, s3d.at(trim, rx=90))
    gusset = s3d.at(end_gusset("gusset", depth, h, t), x=-w / 2 + t / 2, rx=90, rz=90)
    part = s3d.join(sheet, gusset)
    return mounting_holes(part, w, h, hole_d)


def bent_sheet(name, w, h, t):
    r = 11.305
    cy, cz = -36.1, -33.62
    uy, uz = -57.31, 9.54
    a = 50

    def pt(y, z, radius, ang):
        return (y + radius * math.cos(math.radians(ang)), z + radius * math.sin(math.radians(ang)))

    profile = s3d.poly(
        [
            (cy + r, -h / 2),
            (cy + r, cz),
            s3d.arc(center=(cy, cz), r=r, start=0, end=a),
            pt(uy, uz, 8.13, 230),
            s3d.arc(center=(uy, uz), r=8.13, start=230, end=170),
            (-72.74, h / 2),
            (-72.74 + t, h / 2),
            pt(uy, uz, 3.81, 170),
            s3d.arc(center=(uy, uz), r=3.81, start=170, end=230),
            pt(cy, cz, r + t, a),
            s3d.arc(center=(cy, cz), r=r + t, start=a, end=0),
            (cy + r + t, -h / 2),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, w, both=True), rx=90, rz=90)


def end_gusset(name, depth, h, t):
    profile = s3d.poly(
        [
            (-depth / 2, h / 2),
            (depth / 2, h / 2),
            (depth / 2, -20),
            (39, -95),
            (20, -h / 2),
            (-24.8, -h / 2),
            (-24.8, -33.62),
            (-30, -21),
            (-64, 7),
        ]
    )
    ob = s3d.extrude(name, profile, t, both=True)
    ob = s3d.hole(ob, 22.61, on=s3d.Frame((9, -h / 2, t / 2)))
    return ob


def mounting_holes(ob, w, h, d):
    lower = s3d.Frame((0, -20.48, -h / 2 + 16), normal=(0, -1, 0))
    ob = s3d.hole(ob, d, on=s3d.grid(2, 2, w - 42, 46, on=lower).move(y=23))
    upper = s3d.Frame((0, -66, 55), normal=(0, -1, 0))
    ob = s3d.hole(ob, d, on=upper.move(x=-58, y=23))
    ob = s3d.hole(ob, d, on=upper.move(x=-58, y=-34))
    ob = s3d.hole(ob, d, on=upper.move(x=-9, y=-6))
    return ob
