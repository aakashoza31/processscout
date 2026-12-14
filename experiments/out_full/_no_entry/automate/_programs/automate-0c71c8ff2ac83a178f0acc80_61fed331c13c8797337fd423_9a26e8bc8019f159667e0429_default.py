import sand3d as s3d
import math


def height_adjustable_stand():
    part_d = part_d_body()
    base_carriage = stand(part_d, "base_carriage", x=0.01, y=-0.02, z=737.21)
    return s3d.assembly("height_adjustable_stand", part_d, base_carriage)


def stand(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    base_carriage = s3d.at(base_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", base_carriage, frame, kind="prismatic", range=(0, 201.3))
    return base_carriage


def part_d_body():
    top_mounting_plate_piece = s3d.transform(
        top_mounting_plate("part_d_body_top_mounting_plate"), x=0.01, y=-0.02, z=786.94
    )
    part_d_piece = s3d.transform(part_d("part_d_body_part_d"), x=0.01, y=-0.02, z=480.04)
    return s3d.group("part_d_body", top_mounting_plate_piece, part_d_piece)


def base_carriage_body(name):
    base_plate_piece = s3d.transform(base_plate(f"{name}_base_plate"), z=-735.95)
    sliding_tube_piece = s3d.transform(sliding_tube(f"{name}_sliding_tube"), z=-442.58)
    return s3d.group(name, base_plate_piece, sliding_tube_piece)


def top_mounting_plate(name, w=99.95, d=99.95, t=2.13, bore_d=21.84):
    plate = s3d.extrude(name, s3d.rect(w, d, r=t * 2), t, both=True)
    s3d.hole(plate, bore_d)
    s3d.hole(plate, 4.5, on=s3d.grid(2, 1, w - 2 * (t * 2 + 4.5)))
    return plate


def base_plate(name):
    return s3d.extrude(name, s3d.rect(200.03, 200.03), 2.54, both=True)


def sliding_tube(name):
    ob = s3d.extrude(name, s3d.circle(30.48), 584.2, both=True)
    s3d.hole(ob, 28.11)
    return s3d.at(ob)


def part_d(name, shaft_length=565.15, shaft_d=22.86, head_bottom_d=25.4, head_top_d=42.67, head_length=50.8):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, z=-head_length / 2)
    head = s3d.at(s3d.cone("head", head_bottom_d, head_length, d2=head_top_d), z=(shaft_length - head_length) / 2)
    s3d.join(shaft, head)
    return shaft
