import math

import sand3d as s3d


def adjustment_nut_alone():
    b0 = adjustment_nut_body()
    return s3d.assembly("adjustment_nut_alone", b0)


def adjustment_nut_body():
    return s3d.group(
        "adjustment_nut_body",
        s3d.transform(adjustment_nut("adjustment_nut"), x=0, y=0, z=3.25, rx=0, ry=0, rz=0),
    )


def adjustment_nut(name, across=12.83, height=5.556, bore_d=4.7, counter_d=6.35, pitch=1.27):
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, across), height, both=True), rz=90)
    body = turned_chamfers(body, across, height)
    return bore_and_thread(body, bore_d, counter_d, height, pitch)


def turned_chamfers(body, across, height):
    flat_radius = across * math.sqrt(3) / 4
    bevel = (across / 2 - flat_radius) / math.tan(math.radians(60))
    profile = [
        (0, -height / 2),
        (flat_radius, -height / 2),
        (across / 2, -height / 2 + bevel),
        (across / 2, height / 2 - bevel),
        (flat_radius, height / 2),
        (0, height / 2),
    ]
    return s3d.intersect(body, s3d.revolve("turned_chamfers", profile))


def bore_and_thread(body, bore_d, counter_d, height, pitch):
    s3d.hole(body, bore_d)
    s3d.hole(body, bore_d, on=body.face("top"), csk=(counter_d, 90))
    s3d.hole(body, bore_d, on=body.face("bottom"), csk=(counter_d, 90))
    tool = s3d.at(
        s3d.thread("thread_tool", counter_d, height + pitch, pitch),
        z=-height / 2 - pitch / 8,
        rz=180,
    )
    return s3d.cut(body, tool)
