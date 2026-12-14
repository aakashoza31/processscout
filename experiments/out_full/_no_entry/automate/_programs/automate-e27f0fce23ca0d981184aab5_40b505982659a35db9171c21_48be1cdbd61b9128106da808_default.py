import math
import sand3d as s3d


def sliding_latch():
    part_d = part_d_body()
    release_lever = lever(part_d, "release_lever", x=-9.97, y=26.74, z=7.52, ry=-90)
    bolt_carriage = carriage(part_d, "bolt_carriage", x=0.03, y=-69.11, z=16.73, rx=90)
    return s3d.assembly("sliding_latch", part_d, release_lever, bolt_carriage)


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    release_lever = s3d.at(release_lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", release_lever, frame, kind="continuous")
    return release_lever


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bolt_carriage = s3d.at(bolt_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", bolt_carriage, frame, kind="prismatic", range=(-13.8, 13.8))
    return bolt_carriage


def part_d_body():
    pivot_pin_piece = s3d.transform(pivot_pin("pivot_pin_piece"), x=-4.97, y=26.74, z=7.52, rx=0, ry=0, rz=0)
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=0.03, y=-39.45, z=14.51, rx=0, ry=0, rz=0
    )
    return s3d.group("part_d_body", pivot_pin_piece, mounting_plate_piece)


def release_lever_body(name):
    release_lever_piece = s3d.transform(release_cam(f"{name}_piece"), x=10.29, y=0, z=-5, rx=0, ry=90, rz=0)
    return s3d.group(name, release_lever_piece)


def bolt_carriage_body(name):
    bolt_carriage_piece = s3d.transform(sliding_bolt(f"{name}_piece"), x=0, y=23.01, z=-69.15, rx=-90, ry=0, rz=0)
    return s3d.group(name, bolt_carriage_piece)


def release_cam(
    name,
    thickness=10,
    width=15,
    height=35.58,
    bore_d=5,
    heel_z=-10.29,
    nose_y=0.18,
    nose_z=13.45,
    nose_d=8.69,
):
    r = width / 2
    profile = cam_outline(r, heel_z, nose_y, nose_z, nose_d / 2, height / 2)
    cam = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90, rz=90)
    return pivot_bore(cam, bore_d, thickness, heel_z)


def cam_outline(r, heel_z, nose_y, nose_z, nose_r, top):
    return s3d.poly(
        [
            (-r, heel_z),
            s3d.arc(center=(0, heel_z), r=r, start=180, end=360),
            s3d.spline([(r, heel_z), (r * 0.87, 0), (r * 0.55, nose_z * 0.65), (nose_y, top)]),
            s3d.arc(center=(nose_y, nose_z), r=nose_r, start=90, end=195),
            s3d.spline(
                [
                    (nose_y - nose_r * 0.966, nose_z - nose_r * 0.259),
                    (-r * 0.59, nose_z * 0.65),
                    (-r * 0.82, 0),
                    (-r, heel_z),
                ]
            ),
        ]
    )


def pivot_bore(cam, diameter, thickness, z):
    return s3d.hole(cam, diameter, on=s3d.Frame((thickness / 2, 0, z), normal=(1, 0, 0)))


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 10.0, both=True), ry=90)


def sliding_bolt(
    name,
    width=25,
    length=138.3,
    height=46.02,
    relief_start=4.63,
    pin_d=5,
    pin_pitch=15.26,
    pin_y=26.69,
    pin_z=-15.94,
):
    body = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    body = end_relief(body, width, length, height, relief_start)
    pins = s3d.extrude("pins", s3d.circle(pin_d), width / 2)
    pins = s3d.at(pins, on=s3d.grid(1, 2, 0, pin_pitch), ry=90, x=-width / 2, y=pin_y, z=pin_z)
    return s3d.join(body, pins)


def end_relief(body, width, length, height, start):
    tool = s3d.extrude("end_relief", s3d.rect(width / 2, length / 2 - start), height / 2)
    tool = s3d.at(tool, x=-width / 4, y=(length / 2 + start) / 2, z=-height / 2)
    return s3d.cut(body, tool)


def mounting_plate(name):
    return s3d.extrude(name, s3d.rect(25.0, 59.32), 4.44, both=True)
