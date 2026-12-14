import math

import sand3d as s3d


def m10_lock_nut_alone():
    b0 = m10_lock_nut_body()
    return s3d.assembly("m10_lock_nut_alone", b0)


def m10_lock_nut_body():
    return s3d.group(
        "m10_lock_nut_body",
        s3d.transform(m10_lock_nut("m10_lock_nut"), x=0, y=0, z=10.26, rx=0, ry=0, rz=0),
    )


def m10_lock_nut(
    name, length=10, across_flats=17, bore_d=8.75, collar_r=2, mouth_d=12, thread_d=10, pitch=1.25
):
    radius = across_flats / math.sqrt(3)
    half = length / 2
    shoulder = half - collar_r
    bevel = (radius - across_flats / 2) / math.tan(math.radians(60))
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, radius * 2), length - collar_r), z=-half)
    envelope = s3d.revolve(
        "end_chamfers",
        s3d.poly(
            [
                (0, -half),
                (across_flats / 2, -half),
                (radius, -half + bevel),
                (radius, shoulder - bevel),
                (across_flats / 2, shoulder),
                (0, shoulder),
            ]
        ),
    )
    body = s3d.intersect(body, envelope)
    body = s3d.join(body, rounded_collar(across_flats / 2, collar_r, shoulder))
    body = s3d.hole(body, bore_d)
    body = internal_thread(body, thread_d, length, pitch)
    body = mouth_chamfers(body, mouth_d, bore_d, half)
    body = s3d.transform(body, rz=90)
    return s3d.transform(body, ry=90)


def rounded_collar(radius, fillet_r, shoulder):
    profile = s3d.poly(
        [
            (0, shoulder),
            (radius, shoulder),
            s3d.arc(center=(radius - fillet_r, shoulder), r=fillet_r, start=0, end=90),
            (0, shoulder + fillet_r),
        ]
    )
    return s3d.revolve("locking_collar", profile)


def internal_thread(body, diameter, length, pitch):
    tool = s3d.at(s3d.thread("thread_tool", diameter, length, pitch), z=-length / 2, rz=180)
    return s3d.cut(body, tool)


def mouth_chamfers(body, mouth_d, bore_d, half):
    body = s3d.hole(body, bore_d, on=s3d.Frame((0, 0, half)), csk=(mouth_d, 90))
    return s3d.hole(body, bore_d, on=s3d.Frame((0, 0, -half), normal=(0, 0, -1)), csk=(mouth_d, 90))
