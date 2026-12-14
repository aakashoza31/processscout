import math
import sand3d as s3d


def pipe_support():
    fixed_mount = fixed_mount_body()
    sliding_bushing = sliding_spinning_bushing(fixed_mount, "sliding_bushing", x=-3.96, y=-2.03, z=18.99, rx=90, rz=90)
    return s3d.assembly("pipe_support", fixed_mount, sliding_bushing, sliding_bushing=sliding_bushing)


def sliding_spinning_bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    sliding_bushing = s3d.at(sliding_bushing_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", sliding_bushing, frame, kind="prismatic", range=(-4.5, 12.5))
    s3d.joint(f"{name}_spin", sliding_bushing, frame_2, kind="continuous")
    return sliding_bushing


def fixed_mount_body():
    mounting_bracket_piece = mounting_bracket("mounting_bracket")
    mounting_bracket_piece = s3d.transform(mounting_bracket_piece, x=0.04, y=-0.03, z=11.99, rx=0, ry=0, rz=0)
    return s3d.group("fixed_mount", mounting_bracket_piece)


def sliding_bushing_body(name):
    bushing_piece = bushing(f"{name}_piece")
    bushing_piece = s3d.transform(bushing_piece, x=0, y=0, z=-2, rx=90, ry=0, rz=0)
    return s3d.group(name, bushing_piece)


def mounting_bracket(name, w=32, t=4, h=24):
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    s3d.hole(plate, 15.05, on=[(-4, 7)])
    s3d.hole(plate, 4, on=[(-4, -3.73), (-4, -8.93)])
    return s3d.at(plate, rx=90)


def bushing(name):
    ob = s3d.extrude(name, s3d.circle(15.0), 4.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob, rx=90)
