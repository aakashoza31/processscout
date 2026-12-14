import math
import sand3d as s3d


def pyramid_spinner():
    pivot_mount = pivot_mount_body()
    rotor = spinning_rotor(pivot_mount, "rotor", x=0.03, y=11.54, z=24.98)
    return s3d.assembly("pyramid_spinner", pivot_mount, rotor)


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def pivot_mount_body():
    pivot_pin_piece = pivot_pin("pivot_pin_piece")
    pivot_pin_piece = s3d.transform(pivot_pin_piece, x=0.03, y=11.54, z=2.48, rx=0, ry=0, rz=0)
    return s3d.group("pivot_mount", pivot_pin_piece)


def rotor_body(name):
    rotor_piece = pyramid_rotor(f"{name}_piece")
    rotor_piece = s3d.transform(rotor_piece, x=0, y=-11.55, z=32.61, rx=0, ry=0, rz=180)
    return s3d.group(name, rotor_piece)


def pyramid_rotor(name, w=80, d=69.28, h=65.22):
    inradius = d / 3
    outline = s3d.polygon(3, w * 2 / math.sqrt(3))
    solid = s3d.extrude(name, outline, h, taper=math.degrees(math.atan(inradius / h)))
    return s3d.at(solid, ry=180, rz=270, y=-d / 6, z=h / 2)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.0), 5.0, both=True))
