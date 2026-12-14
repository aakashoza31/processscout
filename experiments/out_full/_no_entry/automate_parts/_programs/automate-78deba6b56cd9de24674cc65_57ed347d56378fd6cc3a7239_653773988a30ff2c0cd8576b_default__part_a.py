import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=38.43, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=133.51,
    d=179.31,
    h=76.86,
    bore_d=40.4,
    bore_l=65.85,
    rim_d=45.5,
    bore_y=56.47,
    tilt=2.65,
    foot=8,
):
    body = s3d.loft(
        name,
        s3d.station(-h / 2, w, d),
        s3d.station(-h / 2 + foot, w, d),
        s3d.station(-h / 4, w * 0.91, d * 0.90, y=foot),
        s3d.station(0, w * 0.72, d * 0.69, y=bore_y * 0.43),
        s3d.station(h / 4, w * 0.51, d * 0.47, y=bore_y * 0.74),
        s3d.station(h / 2, rim_d, rim_d, y=bore_y - h / 2 * math.sin(math.radians(tilt))),
    )
    return bore(body, bore_d, bore_l, bore_y, tilt, h)


def bore(body, diameter, length, y, tilt, height):
    frame = s3d.Frame(
        (0, y - height / 2 * math.sin(math.radians(tilt)), height / 2),
        normal=(0, -math.sin(math.radians(tilt)), math.cos(math.radians(tilt))),
    )
    return s3d.hole(body, diameter, depth=length, on=frame)
