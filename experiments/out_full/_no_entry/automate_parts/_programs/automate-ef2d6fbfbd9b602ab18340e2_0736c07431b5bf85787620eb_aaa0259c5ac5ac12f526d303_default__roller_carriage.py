import math

import sand3d as s3d


def roller_carriage_alone():
    b0 = roller_carriage_body()
    return s3d.assembly("roller_carriage_alone", b0)


def roller_carriage_body():
    return s3d.group(
        "roller_carriage_body",
        s3d.transform(roller_carriage("roller_carriage"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def roller_carriage(
    name,
    w=54,
    length=120,
    height=42,
    crown=35,
    channel=24,
    shoulder=14,
    bore_d=22,
    bore_pitch=30,
    small_d=5,
    mount_d=6.8,
    drill_pitch=39,
    mount_pitch=90,
    small_depth=20,
    mount_depth=25.75,
):
    profile = s3d.poly(
        [
            (-w / 2, -height / 2),
            (-w / 2, shoulder),
            (-crown / 2, shoulder),
            (-crown / 2, height / 2),
            (crown / 2, height / 2),
            (crown / 2, shoulder),
            (w / 2, shoulder),
            (w / 2, -height / 2),
            (channel / 2, -height / 2),
            (channel / 2, 0),
            (-channel / 2, 0),
            (-channel / 2, -height / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    body = roller_bores(body, bore_d, bore_pitch, height / 2)
    body = underside_drills(body, small_d, small_depth, drill_pitch, 0, height, 1)
    body = underside_drills(body, mount_d, mount_depth, drill_pitch, mount_pitch, height, 2)
    return body


def roller_bores(body, d, pitch, depth):
    return s3d.hole(body, d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, depth))), depth=depth)


def underside_drills(body, d, depth, px, py, height, rows):
    frames = s3d.grid(2, rows, px, py, on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1)))
    body = s3d.hole(body, d, on=frames, depth=depth)
    tip = s3d.at(s3d.cone("drill_point", d, d / (2 * math.tan(math.radians(60)))), z=-depth, rx=180)
    return s3d.cut(body, s3d.at(tip, on=frames))
