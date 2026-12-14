import math

import sand3d as s3d


def part_e_alone():
    b0 = part_e_body()
    return s3d.assembly("part_e_alone", b0)


def part_e_body():
    return s3d.group(
        "part_e_body",
        s3d.transform(part_e("part_e"), x=0, y=0, z=137.91, rx=0, ry=0, rz=0),
    )


def part_e(
    name,
    w=300,
    d=90,
    h=270,
    t=10,
    web_pitch=90,
    web_width=20,
    radius=442.745,
    curve_center=464.73,
    lug_bore=6,
):
    rail = rail_shape(name, w, d, t)
    rail = s3d.at(rail, z=h / 2 - t)
    lower = s3d.transform(s3d.copy(rail), mirror="z")
    plate = curved_web(name + "_web", web_width, h - 2 * t, d, radius, curve_center)
    plate = s3d.at(plate, x=web_pitch / 2)
    lug = mounting_lug(name + "_lug", t, lug_bore)
    lug = s3d.at(lug, x=web_pitch / 2 + t / 2, y=-d / 2 + t * 1.5, z=2 * t)
    plate = s3d.join(plate, lug)
    twin = s3d.transform(s3d.copy(plate), mirror="x")
    return s3d.join(rail, lower, plate, twin)


def rail_shape(name, w, d, t):
    profile = s3d.poly(
        [
            (-w / 2, -d / 6),
            (-w / 4, -d / 6),
            (-w / 8, -d / 6 - t),
            (w / 8, -d / 6 - t),
            (w / 4, -d / 6),
            (w / 2, -d / 6),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    rail = s3d.extrude(name, profile, t)
    return s3d.fillet(rail, t / 2 - 0.01)


def curved_web(name, width, h, d, radius, center):
    end_y = center - math.sqrt(radius**2 - (h / 2) ** 2)
    angle = math.degrees(math.asin(h / 2 / radius))
    profile = s3d.poly(
        [
            (-2 * d / 9, -h / 2),
            (end_y, -h / 2),
            s3d.arc(center=(center, 0), r=radius, start=180 + angle, end=180 - angle),
            (-2 * d / 9, h / 2),
        ]
    )
    plate = s3d.extrude(name, profile, width, both=True)
    plate = s3d.fillet(plate, width / 4 - 0.01)
    return s3d.at(plate, rx=90, rz=90)


def mounting_lug(name, t, bore):
    lug = s3d.extrude(name, s3d.slot(3 * t, 2 * t), t / 2, both=True)
    lug = s3d.hole(lug, bore, on=(-t / 2, 0))
    return s3d.at(lug, rx=90, rz=90)
