import math
import sand3d as s3d


def shaft_bushing_assembly():
    fixed_bushing = fixed_bushing_body()
    sliding_shaft = shaft(fixed_bushing, "sliding_shaft", x=28.19, z=11.1, ry=90)
    sliding_bushing = sleeve(sliding_shaft, "sliding_bushing", z=-36.07, rx=180)
    left_spacer = sliding_spacer(sliding_shaft, "left_spacer", z=48.01)
    right_spacer = sliding_spacer(sliding_shaft, "right_spacer", z=-104.39, rx=-180)
    return s3d.assembly(
        "shaft_bushing_assembly", fixed_bushing, sliding_shaft, sliding_bushing, left_spacer, right_spacer
    )


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shaft = s3d.at(sliding_shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_shaft, frame, kind="prismatic", range=(-15.2, 15.2))
    return sliding_shaft


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_bushing = s3d.at(sliding_bushing_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_bushing, frame, kind="prismatic", range=(-71.4, 55.6))
    return sliding_bushing


def sliding_spacer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer = s3d.at(spacer_body(name), on=frame)
    s3d.joint(f"{name}_slide", spacer, frame, kind="prismatic", range=(-127, 0))
    return spacer


def fixed_bushing_body():
    bushing_piece = bushing("bushing_1")
    bushing_piece = s3d.transform(bushing_piece, x=29.78, y=0, z=11.1, rx=0, ry=0, rz=0)
    return s3d.group("fixed_bushing", bushing_piece)


def sliding_shaft_body(name):
    piece = axle(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-28.19, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def sliding_bushing_body(name):
    piece = bushing(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=0, ry=-90, rz=0)
    return s3d.group(name, piece)


def spacer_body(name):
    piece = spacer(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-12.7, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def bushing(name, length=25.4, flange_d=22.23, flange_l=3.17, body_d=15.88, bore_d=11.62):
    flange_x = length / 2 - flange_l / 2
    body_l = length - flange_l
    body_x = -length / 2 + body_l / 2
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), x=flange_x, ry=90)
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(body_d), body_l, both=True), x=body_x, ry=90)
    part = s3d.join(flange, barrel)
    s3d.hole(part, bore_d, depth=length, on=s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0)))
    return part


def spacer(name):
    ob = s3d.extrude(name, s3d.circle(15.88), 25.4, both=True)
    s3d.hole(ob, 11.62)
    return s3d.at(ob, ry=90)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(11.11), 152.4, both=True), ry=90)
