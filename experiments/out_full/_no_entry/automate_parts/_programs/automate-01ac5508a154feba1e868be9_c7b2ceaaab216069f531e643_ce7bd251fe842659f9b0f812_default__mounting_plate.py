import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=16.8, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=221.3, d=138, h=33, t=5, end_r=78.06, bore=56, screw=2.9):
    cx, cy = -9.89, -0.19
    ztop = h / 2
    left = -108.39
    rc = 10
    ex = 35.11
    a = math.degrees(math.asin(d / (2 * end_r)))
    xe = ex + math.sqrt(end_r**2 - (d / 2) ** 2)
    profile = s3d.poly(
        [
            (left + rc, cy - d / 2),
            (xe, cy - d / 2),
            s3d.arc(center=(ex, cy), r=end_r, start=-a, end=a),
            (left + rc, cy + d / 2),
            s3d.arc(center=(left + rc, cy + d / 2 - rc), r=rc, start=90, end=180),
            (left, cy - d / 2 + rc),
            s3d.arc(center=(left + rc, cy - d / 2 + rc), r=rc, start=180, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, t), z=ztop - t)
    plate = s3d.hole(plate, bore, on=s3d.Frame((cx, cy, ztop)), csk=(bore + 1.6, 90))
    plate = mounting_bosses(plate, cx - 82, cy, ztop, t, 105, 23, 27)
    plate = s3d.hole(
        plate, 12, on=[s3d.Frame((12.71, -52.82, ztop)), s3d.Frame((-32.69, 52.34, ztop))]
    )
    plate = s3d.hole(plate, screw, on=s3d.grid(2, 2, 90, 90, on=s3d.Frame((cx, cy, ztop))))
    # Four edge stiffeners, staggered on opposite sides of the plate.
    plate = edge_bracket(
        plate, -61.39, -59.615, ztop - t, depth=18.15, height=20, screw=screw, side=1
    )
    plate = edge_bracket(
        plate, -0.39, -59.615, ztop - t, depth=18.15, height=20, screw=screw, side=-1
    )
    plate = edge_bracket(
        plate, -17.39, 59.235, ztop - t, depth=18.15, height=20, screw=screw, side=1
    )
    plate = edge_bracket(
        plate, 43.61, 59.235, ztop - t, depth=18.15, height=20, screw=screw, side=-1
    )
    plate = deep_bracket(plate, -50.89, 33.81, ztop - t, h - t, screw)
    rib = s3d.at(
        s3d.extrude("rear stiffener", s3d.rect(16, 8), h - t), x=-68.39, y=-16.19, z=ztop - h
    )
    plate = s3d.join(plate, rib)
    clip = s3d.extrude("clip", s3d.rect(12, 12), 7)
    clips = s3d.at(clip, on=s3d.grid(2, 2, 48, 44, on=s3d.Frame((59.11, cy, ztop - t - 7))))
    plate = s3d.join(plate, clips)
    return plate


def mounting_bosses(plate, x, y, top, t, pitch, d, outer):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top - t - 7.3)))
    bosses = s3d.at(s3d.cylinder("boss", outer, 7.3), on=frames)
    plate = s3d.join(plate, bosses)
    return s3d.hole(plate, d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top))))


def edge_bracket(plate, x, y, z, depth, height, screw, side):
    p = s3d.poly([(-11, 0), (11, 0), (side * 3 + 5, -height), (side * 3 - 5, -height)])
    rib = s3d.at(s3d.extrude("rib", p, depth, both=True), rx=90, x=x, y=y, z=z)
    rib = s3d.hole(
        rib,
        screw,
        on=s3d.grid(
            1,
            2,
            0,
            10,
            on=s3d.Frame((x + side * 3, y - depth / 2, z - height / 2), normal=(0, -1, 0)),
        ),
    )
    return s3d.join(plate, rib)


def deep_bracket(plate, x, y, z, height, screw):
    bracket = s3d.at(s3d.extrude("deep bracket", s3d.rect(22, 8), height), x=x, y=y, z=z - height)
    bracket = s3d.hole(bracket, screw, on=s3d.grid(2, 1, 10, on=s3d.Frame((x, y, z))))
    return s3d.join(plate, bracket)
