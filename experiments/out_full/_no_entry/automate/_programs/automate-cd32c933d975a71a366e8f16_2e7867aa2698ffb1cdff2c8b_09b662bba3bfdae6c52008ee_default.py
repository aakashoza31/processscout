import math
import sand3d as s3d


def sliding_bent_handle():
    shaft = shaft_body()
    grip = sliding_grip(shaft, "grip", x=18.42, y=-15.32, z=85.49, rx=110.79, ry=-26.79, rz=-87.53)
    return s3d.assembly("sliding_bent_handle", shaft, grip)


def sliding_grip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    grip = s3d.at(grip_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_slide", grip, frame, kind="prismatic", range=(-24.6, 64.3))
    return grip


def shaft_body():
    handle_shaft = s3d.transform(
        handle_shaft_part("a handle_shaft"), x=-0.03, y=-19.3, z=79.19, rx=18.47, ry=0, rz=-77.82
    )
    return s3d.group("shaft", handle_shaft)


def grip_body(name):
    curved_grip_piece = s3d.transform(curved_grip(f"{name}_piece"), x=-17.13, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, curved_grip_piece)


def handle_shaft_part(name):
    return s3d.at(s3d.extrude(name, s3d.circle(38.1), 127.0, both=True), rx=90)


def curved_grip(name, major_d=76.2, wire_d=38.1, end_angle=63.65):
    radius = major_d / 2
    outer_radius = radius + wire_d / 2
    grip = s3d.wire(name, s3d.arc(r=radius, start=end_angle, end=360 - end_angle), wire_d)
    centre_shift = outer_radius * (1 - math.cos(math.radians(end_angle))) / 2
    return s3d.at(grip, rx=90, x=centre_shift)
