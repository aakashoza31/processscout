import math
import sand3d as s3d


def sliding_tube_mount():
    plate_support = plate_support_body()
    tube_carriage = carriage(plate_support, "tube_carriage", x=304.78, y=-323.97, z=380.96, rx=-90, ry=-21.71)
    return s3d.assembly("sliding_tube_mount", plate_support, tube_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tube_carriage = s3d.at(tube_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", tube_carriage, frame, kind="prismatic", range=(0, 648))
    s3d.joint(f"{name}_spin", tube_carriage, frame, kind="continuous")
    return tube_carriage


def plate_support_body():
    mounting_plate_piece = mounting_plate("mounting_plate")
    mounting_plate_piece = s3d.transform(mounting_plate_piece, x=-0.02, y=743.1, z=380.96, rx=0, ry=0, rz=0)
    return s3d.group("plate_support", mounting_plate_piece)


def tube_carriage_body(name):
    tube_carriage_piece = guide_tube(f"{name}_piece")
    tube_carriage_piece = s3d.transform(tube_carriage_piece, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, tube_carriage_piece)


def guide_tube(name):
    ob = s3d.extrude(name, s3d.circle(184.15), 1016.0, both=True)
    s3d.hole(ob, 136.53)
    return s3d.at(ob, rx=90)


def mounting_plate(
    name, width=1219.2, height=762, thickness=25.4, boss_length=152.4, boss_root=149.23, boss_tip=76.2, boss_x=304.8
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, height), thickness), rx=90, y=88.9)
    boss = s3d.at(s3d.cone("boss", boss_root, boss_length, d2=boss_tip), rx=90, x=boss_x, y=63.5)
    s3d.join(plate, boss)
    return plate
