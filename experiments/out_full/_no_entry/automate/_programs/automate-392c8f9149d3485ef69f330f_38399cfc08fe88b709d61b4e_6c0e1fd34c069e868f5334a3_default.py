import sand3d as s3d
import math


def shaft_bushing_assembly():
    shaft_mount = shaft_mount_body()
    sliding_bushing = shaft_bushing(shaft_mount, "sliding_bushing", x=-84.71, z=127.2, rx=-90, ry=-42.96, rz=-90)
    return s3d.assembly("shaft_bushing_assembly", shaft_mount, sliding_bushing)


def shaft_bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bushing = s3d.at(sliding_bushing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", bushing, frame, kind="prismatic", range=(0, 169.4))
    s3d.joint(f"{name}_spin", bushing, frame, kind="continuous")
    return bushing


def shaft_mount_body():
    shaft_piece = s3d.transform(shaft("shaft_mount_piece"), x=34.7, z=127.2)
    return s3d.group("shaft_mount", shaft_piece)


def sliding_bushing_body(name):
    piece = s3d.transform(bushing(f"{name}_piece"), rx=0, ry=-90, rz=-90)
    return s3d.group(name, piece)


def bushing(name, length=150, outer_d=180, bore_d=100):
    profile = [
        (bore_d / 2, -length / 2),
        (outer_d / 2, -length / 2),
        (outer_d / 2, length / 2),
        (bore_d / 2, length / 2),
    ]
    body = s3d.revolve(name, profile, angle=270)
    return s3d.at(body, ry=-90)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(100.0), 250.0, both=True), ry=90)
