import sand3d as s3d
import math


def razor_blade_holder():
    holder = holder_body()
    blade = spinning_blade(holder, "blade", y=-4.32, z=52.4)
    return s3d.assembly("razor_blade_holder", holder, blade)


def spinning_blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade = s3d.at(blade_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", blade, frame, kind="continuous")
    return blade


def holder_body():
    holder_block_piece = holder_block("holder_block_piece")
    holder_block_piece = s3d.transform(holder_block_piece, x=0, y=5.2, z=26.2, rx=0, ry=0, rz=0)
    return s3d.group("holder", holder_block_piece)


def blade_body(name):
    blade_piece = razor_blade(f"{name}_piece")
    blade_piece = s3d.transform(blade_piece, x=8.42, y=-5.01, z=0, rx=0, ry=90, rz=-30)
    return s3d.group(name, blade_piece)


def holder_block(name):
    return s3d.extrude(name, s3d.rect(77.58, 19.05), 52.41, both=True)


def razor_blade(name, w=39.7, h=19.6, t=1):
    blade = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    slot = s3d.at(s3d.extrude("slot_tool", s3d.slot(6.3, 2.4), t + 2, both=True), rx=90)
    blade = s3d.cut(blade, s3d.at(slot, z=1.07))
    notch = s3d.at(s3d.extrude("notch_tool", s3d.circle(2.7), t + 2, both=True), rx=90)
    blade = s3d.cut(blade, s3d.at(notch, x=w / 2, z=1.07), s3d.at(s3d.copy(notch), x=-w / 2, z=1.07))
    return blade
