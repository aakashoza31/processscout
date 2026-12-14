import math

import sand3d as s3d


def slotted_hook_lever_alone():
    b0 = slotted_hook_lever_body()
    return s3d.assembly("slotted_hook_lever_alone", b0)


def slotted_hook_lever_body():
    return s3d.group(
        "slotted_hook_lever_body",
        s3d.transform(slotted_hook_lever("slotted_hook_lever"), x=0, y=0, z=1.75, rx=0, ry=0, rz=0),
    )


def slotted_hook_lever(name, w=55.3, length=172.94, t=3.5):
    outline = lever_outline(w, length)
    plate = s3d.extrude(name, outline, t, both=True)
    plate = lever_slot(plate)
    s3d.hole(plate, 13, on=(12.65, -64.32))
    s3d.hole(plate, 4, on=(2.36, -81.47))
    return plate


def lever_outline(w, length):
    # Measured tangent stations of the hook and the two circular ends.
    return s3d.poly(
        [
            s3d.arc(center=(5.9, 76.46), r=10, start=90, end=4),
            s3d.arc(center=(12.65, -64.32), r=15, start=4, end=-89),
            s3d.arc(center=(13.13, -86.01), r=6.71, start=91, end=157),
            s3d.arc(center=(2.36, -81.47), r=5, start=-23, end=-180),
            (-0.06, 69.22),
            s3d.arc(center=(-5.06, 69.22), r=5, start=0, end=100),
            s3d.arc(center=(-23.7, 75.02), r=3.95, start=260, end=119),
            s3d.arc(center=(5.2, 23.09), r=63.38, start=119, end=89.37),
        ]
    )


def lever_slot(plate, top_d=8.93, corner_d=6):
    profile = s3d.poly(
        [
            s3d.arc(center=(9.66, 25.97), r=top_d / 2, start=180, end=-5),
            s3d.arc(center=(17.22, -46.91), r=corner_d / 2, start=-5, end=-120),
            s3d.arc(center=(13.13, -86.01), r=36.2, start=86, end=97),
            s3d.arc(center=(6.95, -47.25), r=corner_d / 2, start=-60, end=-180),
        ]
    )
    return s3d.pocket(plate, profile)
