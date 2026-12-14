import math

import sand3d as s3d


def flanged_nut_alone():
    b0 = flanged_nut_body()
    return s3d.assembly("flanged_nut_alone", b0)


def flanged_nut_body():
    return s3d.group(
        "flanged_nut_body",
        s3d.transform(flanged_nut("flanged_nut"), x=0, y=0, z=3.42, rx=0, ry=0, rz=0),
    )


def flanged_nut(
    name,
    across=6.58,
    body_h=2.5,
    bore_d=3.0,
    minor_d=2.35,
    flange_d=4.79,
    flange_h=0.38,
    pitch=0.48,
    end_y=1.18,
):
    flat = across * math.cos(math.radians(30))
    bevel = (across - flat) / 2 / math.tan(math.radians(60))
    body = s3d.extrude(name, s3d.polygon(6, across), body_h)
    body = s3d.transform(body, rz=30)
    envelope = s3d.revolve(
        "end chamfers",
        s3d.poly(
            [
                (0, 0),
                (flat / 2, 0),
                (across / 2, bevel),
                (across / 2, body_h - bevel),
                (flat / 2, body_h),
                (0, body_h),
            ]
        ),
    )
    body = s3d.intersect(body, envelope)
    body = s3d.hole(body, minor_d)
    body = thread_reliefs(body, bore_d, body_h, pitch)
    body = s3d.hole(body, minor_d, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)), csk=(bore_d, 90))
    body = s3d.hole(body, minor_d, on=s3d.Frame((0, 0, body_h)), csk=(bore_d, 90))
    flange = s3d.cylinder("flange", flange_d, flange_h + flange_h / 100)
    flange = s3d.hole(flange, bore_d)
    flange = s3d.at(flange, z=-flange_h)
    body = s3d.join(body, flange)
    return s3d.transform(body, rx=90, y=end_y)


def thread_reliefs(body, major, length, pitch):
    tool = s3d.thread("internal thread", major, length + 2 * pitch, pitch)
    tool = s3d.at(tool, z=-pitch)
    return s3d.cut(body, tool)
