import math
import sand3d as s3d


def rotary_disc_assembly():
    fixed_disc = fixed_disc_body()
    turning_disc = rotary_disc(fixed_disc, "turning_disc", x=-0.01, y=-14.39, z=159.38, rx=-39.89, ry=44.73, rz=40.1)
    return s3d.assembly("rotary_disc_assembly", fixed_disc, turning_disc)


def rotary_disc(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turning_disc = s3d.at(turning_disc_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", turning_disc, frame, kind="continuous")
    return turning_disc


def fixed_disc_body():
    slotted_rotary_disc_1 = slotted_rotary_disc("slotted_rotary_disc_1")
    s3d.transform(slotted_rotary_disc_1, x=-0.01, y=-35.69, z=145.53, rx=-56.97, ry=0, rz=0)
    return s3d.group("fixed_disc", slotted_rotary_disc_1)


def turning_disc_body(name):
    piece = slotted_rotary_disc(f"{name}_piece")
    s3d.transform(piece, x=0, y=0, z=25.4, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def slotted_rotary_disc(name, d=254, thickness=50.8, bore_d=25.4, slot_w=20.32, slot_l=76.2, slot_offset=63.5):
    disc = s3d.extrude(name, s3d.circle(d), thickness, both=True)
    s3d.hole(disc, bore_d)
    slot_tool = s3d.extrude("slot_tool", s3d.rect(slot_w, slot_l), thickness, both=True)
    upper = s3d.at(s3d.copy(slot_tool), y=slot_offset)
    lower = s3d.transform(s3d.copy(upper), mirror="y")
    s3d.cut(disc, upper, lower)
    return disc
