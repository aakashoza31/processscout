import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=6.68, rx=0, ry=0, rz=0),
    )


def hex_nut(
    name,
    diameter=12.85,
    thickness=6.35,
    bore=6.05,
    offset=0.127,
    pitch=0.8,
    face_diameter=9.65,
    mouth=7.06,
    cone_angle=63.43,
):
    radius = diameter / 2
    face_radius = face_diameter / 2
    run = (radius - face_radius) / math.tan(math.radians(cone_angle))
    body = s3d.extrude(name, s3d.polygon(6, diameter), thickness, both=True)
    limit = s3d.revolve(
        "end_chamfers",
        [
            (0, -thickness / 2),
            (face_radius, -thickness / 2),
            (radius, -thickness / 2 + run),
            (radius, thickness / 2 - run),
            (face_radius, thickness / 2),
            (0, thickness / 2),
        ],
    )
    body = s3d.intersect(body, limit)
    body = bore_and_thread(body, bore, mouth, thickness, pitch)
    return s3d.at(body, rx=90, y=offset)


def bore_and_thread(body, bore, mouth, thickness, pitch):
    s3d.hole(body, bore, on=body.face("top"), csk=(mouth, 90))
    s3d.hole(body, bore, on=body.face("bottom"), csk=(mouth, 90))
    cutter = s3d.at(
        s3d.thread("internal_thread", bore + pitch, thickness + 2 * pitch, pitch),
        z=-thickness / 2 - pitch / 2,
    )
    return s3d.cut(body, cutter)
