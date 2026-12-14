import math
import sand3d as s3d


def roller_support():
    housing = housing_body()
    part_b_body = roller(housing, "part_b_body", x=24.95, y=-13.04, z=25.35, ry=-90)
    return s3d.assembly("roller_support", housing, part_b_body)


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_fn(name), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def housing_body():
    roller_housing_piece = roller_housing("roller_housing")
    roller_housing_piece = s3d.transform(roller_housing_piece, x=-0.05, y=0.03, z=32.17, rz=90)
    return s3d.group("housing", roller_housing_piece)


def part_b_body_fn(name):
    part_b_body_piece = part_b(f"{name}_piece")
    part_b_body_piece = s3d.transform(part_b_body_piece, x=0, y=0, z=27, ry=90)
    return s3d.group(name, part_b_body_piece)


def roller_housing(
    name, w=92.26, d=50, h=64.34, bore_d=14, counter_d=21, radius=13, counter_depth=17.8, bore_x=-13.07, bore_z=-6.83
):
    body = s3d.extrude(name, back_outline(w, d, radius), h, both=True)
    side = s3d.extrude("back_rounds", back_outline(h, d, radius), w, both=True)
    s3d.at(side, ry=90)
    s3d.intersect(body, side)
    stepped_bore(body, bore_d, counter_d, counter_depth, d, bore_x, bore_z)
    return body


def back_outline(width, depth, radius):
    x = width / 2
    y = depth / 2
    return s3d.poly(
        [
            (-x, y),
            (-x, -y + radius),
            s3d.arc(center=(-x + radius, -y + radius), r=radius, start=180, end=270),
            (x - radius, -y),
            s3d.arc(center=(x - radius, -y + radius), r=radius, start=270, end=360),
            (x, y),
        ]
    )


def stepped_bore(body, diameter, counter_diameter, counter_depth, depth, x, z):
    frame = s3d.Frame((x, -depth / 2, z), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(body, diameter, on=frame, cbore=(counter_diameter, counter_depth))


def part_b(name):
    return s3d.at(s3d.extrude(name, s3d.circle(37.63), 46.0, both=True), ry=90)
