import math

import sand3d as s3d


def perforated_base_alone():
    b0 = perforated_base_body()
    return s3d.assembly("perforated_base_alone", b0)


def perforated_base_body():
    return s3d.group(
        "perforated_base_body",
        s3d.transform(perforated_base("perforated_base"), x=0, y=0, z=12.51, rx=0, ry=0, rz=0),
    )


def perforated_base(
    name, w=99.24, d=171.24, h=25.02, wall=3, floor=13, lug_d=15, underside_r=25.665
):
    outer_w = w - lug_d - 1.24
    outer_d = d - lug_d - 1.24
    top = h / 2
    deck = top - 12
    base = s3d.at(s3d.extrude(name, s3d.rect(outer_w, outer_d, r=wall), floor), z=deck - floor)
    underside(base, outer_w, outer_d, deck - floor, underside_r)
    rim = s3d.at(s3d.extrude("rim", s3d.rect(outer_w, outer_d, r=wall), top - deck), z=deck)
    s3d.pocket(
        rim,
        s3d.rect(outer_w - 2 * wall, outer_d - 2 * wall, r=wall),
        depth=top - deck,
        on=rim.face("top"),
    )
    s3d.join(base, rim)
    lugs = s3d.at(
        s3d.cylinder("lug", lug_d, floor), on=s3d.grid(2, 2, outer_w, outer_d), z=top - floor
    )
    s3d.join(base, lugs)
    s3d.hole(base, 5, on=s3d.grid(2, 2, outer_w, outer_d).move(z=top))
    rim_windows(base, outer_w, outer_d, wall, top)
    perforations(base, deck)
    return base


def underside(ob, w, d, bottom, r):
    for span, length, turn in [(w, d, 0), (d, w, 90)]:
        center = span / 2 - (r - 5.035)
        cz = bottom + r
        angle = math.degrees(math.acos((span / 2 - center) / r))
        edge_z = cz - r * math.sin(math.radians(angle))
        outline = s3d.poly(
            [
                (-span / 2, cz),
                (span / 2, cz),
                (span / 2, edge_z),
                s3d.arc(center=(center, cz), r=r, start=-angle, end=-90),
                (-center, bottom),
                s3d.arc(center=(-center, cz), r=r, start=270, end=180 + angle),
            ]
        )
        tool = s3d.extrude("underside envelope", outline, length + 2 * r, both=True)
        s3d.at(tool, rx=90, rz=turn)
        s3d.intersect(ob, tool)


def rim_windows(ob, w, d, t, top):
    window_d = 7
    z = top - window_d / 2 - 2
    # Unequal windows leave ribs at the measured support positions.
    for y, length in [(-38, 61), (14, 30), (47, 29)]:
        tool = s3d.extrude("long window", s3d.slot(length, window_d), w + 2 * t, both=True)
        s3d.at(tool, ry=90, rz=90, y=y, z=z)
        s3d.cut(ob, tool)
    face = s3d.Frame((0, d / 2, z), normal=(0, 1, 0))
    s3d.pocket(ob, s3d.slot(20, window_d), depth=t * 2, on=s3d.grid(3, 1, 24, on=face))


def perforations(ob, z):
    # Individually measured drill centres and diameters; the field is intentionally irregular.
    drills = [
        (15.07, -51.68, 24.55),
        (20.74, 43.09, 30.4),
        (-21.65, 12.29, 4.74),
        (3.78, -39.35, 4.91),
        (-11.35, -19.6, 5.04),
        (3.97, -23.02, 5.31),
        (-18.49, 57.98, 5.95),
        (2.23, 13.56, 6.13),
        (19.57, -35.89, 6.77),
        (-26.53, -41.86, 6.82),
        (20.54, -4.78, 6.85),
        (30.69, 3.53, 6.98),
        (-31.61, 7.7, 7.52),
        (32.34, -44.2, 7.65),
        (5.8, 67.26, 7.77),
        (-7.42, -9.09, 7.97),
        (-28.73, 46.35, 8.06),
        (-33.11, 34.75, 8.33),
        (-30.91, -28.9, 8.65),
        (1.98, 28.28, 9.06),
        (-13.74, -59.07, 9.1),
        (-19.13, -33.18, 9.14),
        (30.83, 64.46, 9.44),
        (4.5, -67.63, 9.89),
        (-4.06, 41.34, 10.02),
        (-17.35, 48.97, 10.15),
        (-30.97, 20.47, 10.19),
        (-31.84, -3.59, 10.27),
        (12.93, 21.16, 10.32),
        (-12.85, 66.07, 10.9),
        (-23, -67.36, 11),
        (30.82, -7.32, 11.04),
        (31.35, -62.72, 11.1),
        (10.46, -31.8, 11.23),
        (-18.54, -0.25, 11.77),
        (2, 1.73, 11.83),
        (18.22, 66.01, 11.89),
        (-27.67, 63.81, 12.01),
        (-2.29, 54.84, 12.6),
        (15.26, 6.88, 12.85),
        (-6.29, -31.08, 12.92),
        (-9.95, -46.09, 12.95),
        (27.97, 17.65, 14.35),
        (-30.25, -54.16, 15.04),
        (-22.97, -16.32, 15.42),
        (28.38, -27.02, 16.54),
        (-16.43, 28.61, 19.89),
        (21.65, -68.53, 7.32),
        (-2.63, -57.21, 7.32),
    ]
    for x, y, d in drills:
        s3d.hole(ob, d, on=s3d.Frame((x, y, z)))
    s3d.hole(ob, 5, on=s3d.Frame((-11.4, 12.23, z)), cbore=(10.54, 5))
    s3d.hole(ob, 5, on=s3d.Frame((12.4, -13.43, z)), cbore=(10.37, 5))
