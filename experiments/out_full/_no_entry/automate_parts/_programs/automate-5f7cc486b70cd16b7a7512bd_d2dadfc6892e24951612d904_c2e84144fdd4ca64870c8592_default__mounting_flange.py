import math

import sand3d as s3d


def mounting_flange_alone():
    b0 = mounting_flange_body()
    return s3d.assembly("mounting_flange_alone", b0)


def mounting_flange_body():
    return s3d.group(
        "mounting_flange_body",
        s3d.transform(mounting_flange("mounting_flange"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def mounting_flange(
    name,
    w=95.66,
    t=6.35,
    h=63.5,
    center_d=57.15,
    mount_d=6.76,
    pitch=76.4,
    right_d=19.05,
    left_d=19.46,
    center_x=0.2,
    mount_mid=0.1,
    crown_arc=80,
    ear_arc=120,
):
    outline = flange_outline(
        h / 2, center_x, pitch, mount_mid, left_d / 2, right_d / 2, crown_arc, ear_arc
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, center_d, on=(center_x, 0))
    s3d.hole(plate, mount_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((mount_mid, 0, 0))))
    return s3d.at(plate, rx=90)


def flange_outline(radius, cx, pitch, mid, left_r, right_r, crown_arc, ear_arc):
    a = (180 - crown_arc) / 2
    b = ear_arc / 2
    return s3d.poly(
        [
            s3d.arc(center=(mid + pitch / 2, 0), r=right_r, start=-b, end=b),
            s3d.arc(center=(cx, 0), r=radius, start=a, end=180 - a),
            s3d.arc(center=(mid - pitch / 2, 0), r=left_r, start=180 - b, end=180 + b),
            s3d.arc(center=(cx, 0), r=radius, start=180 + a, end=360 - a),
        ]
    )
