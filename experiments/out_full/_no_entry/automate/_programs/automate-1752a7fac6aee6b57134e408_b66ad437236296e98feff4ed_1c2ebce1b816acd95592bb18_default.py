import math
import sand3d as s3d


def sliding_hook_tool():
    hook = hook_body()
    handle_body = grip(hook, "handle_body", x=12.61, y=-64.29, z=41.66, rx=180)
    return s3d.assembly("sliding_hook_tool", hook, handle_body, hook_body=hook, handle_body=handle_body)


def grip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_body = s3d.at(handle_body_fn(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_slide", handle_body, frame, kind="prismatic", range=(-8, 8))
    s3d.joint(f"{name}_spin", handle_body, frame, kind="continuous")
    return handle_body


def hook_body():
    lever = slotted_hook_lever("slotted_hook_lever")
    lever = s3d.transform(lever, x=-0.04, y=0.03, z=39.91)
    return s3d.group("hook_body", lever)


def handle_body_fn(name):
    piece = s3d.transform(tubular_grip(f"{name}_piece"), z=1.63)
    return s3d.group(name, piece)


def slotted_hook_lever(name, w=55.3, length=172.94, t=3.5):
    outline = lever_outline(w, length)
    plate = s3d.extrude(name, outline, t, both=True)
    plate = lever_slot(plate)
    s3d.hole(plate, 13, on=(12.65, -64.32))
    s3d.hole(plate, 4, on=(2.36, -81.47))
    return plate


def lever_outline(w, length):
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


def tubular_grip(name):
    ob = s3d.extrude(name, s3d.circle(13.0), 80.0, both=True)
    s3d.hole(ob, 9.0)
    return s3d.at(ob)
