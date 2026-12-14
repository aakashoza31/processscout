import math

import sand3d as s3d


def gearbox_housing_alone():
    b0 = gearbox_housing_body()
    return s3d.assembly("gearbox_housing_alone", b0)


def gearbox_housing_body():
    return s3d.group(
        "gearbox_housing_body",
        s3d.transform(gearbox_housing("gearbox_housing"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def gearbox_housing(
    name,
    w=88.45,
    d=39.39,
    h=34.92,
    t=6.85,
    lug_t=6.35,
    bore=13.21,
    gear_center=67.45,
    inner_d=55.53,
    outer_d=81.49,
):
    bottom = -h / 2
    cy = -0.85
    left = -45.15
    shoulder = 12
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(shoulder - left, d, r=lug_t / 2), t),
        x=(left + shoulder) / 2,
        y=cy,
        z=bottom,
    )
    drill_mounts(plate, 5.11, 38.1, 19.05, -22.93, cy)
    s3d.hole(
        plate,
        12.7,
        depth=3.67,
        on=s3d.grid(1, 2, 0, 31.75, on=s3d.Frame((shoulder, cy, bottom + t))),
    )
    end = s3d.at(
        s3d.extrude("end", s3d.rect(w - (shoulder - left), d), t + 1.1),
        x=(shoulder + left + w) / 2,
        y=cy,
        z=bottom,
    )
    s3d.hole(end, inner_d, on=s3d.Frame((gear_center, cy, 0)))
    rim = s3d.at(s3d.tube("rim", outer_d, inner_d, 10), x=gear_center, y=cy, z=bottom + lug_t)
    limit = sector_limit(shoulder, left + w, d, h, gear_center, cy, bottom)
    rim = s3d.intersect(rim, s3d.copy(limit))
    end = s3d.intersect(end, limit)
    tooth_gaps(rim, gear_center, cy, (inner_d + outer_d) / 4, outer_d - inner_d, 11)
    s3d.join(plate, end, rim)
    lug = make_lug(lug_t, 19.05, h - t, bore)
    s3d.at(lug, x=shoulder - lug_t / 2, y=cy, z=bottom + t)
    return s3d.join(plate, lug)


def sector_limit(start, end, d, h, cx, cy, z):
    slope = math.tan(math.radians(30))
    corner = cx - d / 2 / slope
    tip = (cx - end) * slope
    profile = s3d.poly(
        [
            (start, -d / 2),
            (corner, -d / 2),
            (end, -tip),
            (end, tip),
            (corner, d / 2),
            (start, d / 2),
        ]
    )
    return s3d.at(s3d.extrude("limit", profile, h), y=cy, z=z)


def drill_mounts(ob, d, px, py, x, y):
    return s3d.hole(ob, d, on=s3d.grid(2, 2, px, py, on=s3d.Frame((x, y, 0))))


def make_lug(t, w, h, d):
    r = 5.08
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - r),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=0, end=90),
            (-w / 2 + r, h / 2),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )
    ob = s3d.extrude("lug", profile, t, both=True)
    s3d.hole(ob, d, on=(0, h / 2 - 9.03))
    ob = s3d.at(ob, rx=90, rz=90)
    return s3d.transform(ob, z=h / 2)


def tooth_gaps(ob, x, y, r, length, n):
    tool = s3d.extrude("gap", s3d.rect(length, 1.8), 4, both=True)
    frames = s3d.ring(n, r, start=150, angle=60, on=s3d.Frame((x, y, -2.5)))
    return s3d.cut(ob, s3d.at(tool, on=frames))
