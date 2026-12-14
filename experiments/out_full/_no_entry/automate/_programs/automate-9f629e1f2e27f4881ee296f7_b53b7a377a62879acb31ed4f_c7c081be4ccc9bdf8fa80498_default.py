import sand3d as s3d
import math


def indexing_table():
    sleeve_support = sleeve_support_body()
    rotating_table = rotary_table(sleeve_support, "rotating_table", x=-0.01, y=0.02, z=177.83, rx=180)
    spindle_hub = spindle_assembly(rotating_table, "spindle_hub")
    return s3d.assembly("indexing_table", sleeve_support, rotating_table, spindle_hub)


def rotary_table(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_table = s3d.at(rotating_table_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_table, frame, kind="continuous")
    return rotating_table


def spindle_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle_hub = s3d.at(spindle_hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spindle_hub, frame, kind="continuous")
    return spindle_hub


def sleeve_support_body():
    thrust_washer_1 = s3d.transform(thrust_washer("thrust_washer_1"), x=-0.01, y=0.02, z=139.73, rx=0, ry=0, rz=0)
    hollow_sleeve = s3d.transform(hollow_sleeve_part("hollow_sleeve"), x=-0.01, y=0.02, z=76.23, rx=0, ry=0, rz=0)
    thrust_washer_2 = s3d.transform(thrust_washer("thrust_washer_2"), x=-0.01, y=0.02, z=165.13, rx=0, ry=0, rz=0)
    return s3d.group("sleeve_support", thrust_washer_1, hollow_sleeve, thrust_washer_2)


def rotating_table_body(name):
    piece = s3d.transform(perforated_table(f"{name}_piece"), x=0, y=0, z=-12.7, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def spindle_hub_body(name):
    spindle_piece = s3d.transform(spindle(f"{name}_spindle"), x=0, y=0, z=98.43, rx=0, ry=0, rz=0)
    disk_piece = s3d.transform(spindle_disk(f"{name}_spindle_disk"), x=0, y=0, z=9.52, rx=0, ry=0, rz=0)
    ring_piece = s3d.transform(perforated_ring(f"{name}_perforated_ring"), x=0, y=0, z=20.64, rx=0, ry=0, rz=0)
    return s3d.group(name, spindle_piece, disk_piece, ring_piece)


def thrust_washer(name, diameter=508, length=25.4, bore=254):
    return tube(name, diameter, length, bore)


def hollow_sleeve_part(name, diameter=254, length=152.4, bore=241.3):
    return tube(name, diameter, length, bore)


def spindle_disk(name, diameter=304.8, thickness=19.05, bore=12.7):
    ob = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def perforated_table(name, width=609.6, thickness=25.4):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    drill_pattern(plate, width)
    return plate


def drill_pattern(plate, width):
    outer = s3d.ring(5, width * 0.239, start=90)
    middle = s3d.ring(8, width * 0.168, start=22.5)
    inner = s3d.ring(12, width * 0.084)
    s3d.hole(plate, 8, on=outer)
    s3d.hole(plate, 8, on=middle)
    s3d.hole(plate, 8, on=inner)


def spindle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(177.8), 152.4, both=True))


def perforated_ring(name, diameter=304.8, thickness=3.18, hole_d=3.2, pitch_radius=105):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.ring(50, pitch_radius))
    return plate
