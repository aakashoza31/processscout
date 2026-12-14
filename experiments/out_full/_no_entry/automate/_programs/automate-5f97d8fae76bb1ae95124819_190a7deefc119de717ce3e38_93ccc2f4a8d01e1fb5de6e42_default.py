import sand3d as s3d
import math


def pivoting_lever():
    pivot = pivot_body()
    part_b_body = lever(pivot, "part_b_body", x=-9.75, y=10.17, z=23.44, rx=-90, ry=-9.8)
    return s3d.assembly("pivoting_lever", pivot, part_b_body)


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(
        part_b_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def pivot_body():
    pivot_pin_piece = s3d.transform(pivot_pin("pivot_pin_piece"), x=-9.75, y=16.84, z=23.44, rx=90, ry=0, rz=0)
    return s3d.group("pivot", pivot_pin_piece)


def part_b_body_fn(name):
    part_b_body_piece = s3d.transform(part_b(f"{name}_piece"), x=12.7, y=-16.38, z=-10.15, rx=-90, ry=0, rz=0)
    return s3d.group(name, part_b_body_piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.97), 5.13, both=True))


def part_b(
    name,
    length=236.21,
    width=56.53,
    height=43.94,
    wall=2.51,
    rail_width=25.4,
    base_thickness=5.84,
    corner=6.35,
):
    bottom = -height / 2
    top = bottom + base_thickness
    overlap = 0.01
    base = s3d.at(
        s3d.extrude(name, s3d.rect(length - 1.31, rail_width, r=corner), base_thickness),
        y=-(width - rail_width) / 2 + 0.63,
        z=bottom,
    )
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(rail_width * 2.5, width - 1.26, r=corner), base_thickness),
        x=-rail_width / 2,
        z=bottom,
    )
    s3d.join(base, foot)
    rail_groove(base, length - rail_width / 2, 4.48, -19.05, bottom + 1.27, base_thickness - 1.27)
    flange = make_flange(rail_width * 2, height - base_thickness + overlap, 1.9, corner)
    s3d.at(flange, y=-21.29, z=top - overlap)
    s3d.join(base, flange)
    housing = s3d.at(
        s3d.extrude("housing", s3d.rect(rail_width, 34.29), height - base_thickness + overlap),
        x=-rail_width / 2,
        y=5.415,
        z=top - overlap,
    )
    housing_slot(
        housing,
        rail_width - 2 * wall,
        34.29,
        3.17,
        height / 2 - 9.58,
        (-rail_width / 2, 5.415, height / 2),
    )
    cross_bore(housing, 6.22, (-rail_width / 2, -11.73, height / 2 - 5.59))
    s3d.join(base, housing)
    return base


def rail_groove(ob, length, width, y, z, depth):
    return s3d.pocket(ob, s3d.rect(length, width), depth=depth, on=s3d.Frame((0, y, z + depth)))


def housing_slot(ob, width, depth, back, drop, center):
    return s3d.pocket(ob, s3d.rect(width, depth), depth=drop, on=s3d.Frame(center).move(y=back))


def cross_bore(ob, diameter, position):
    return s3d.hole(ob, diameter, on=s3d.Frame(position, normal=(0, -1, 0)))


def make_flange(width, height, thickness, radius):
    profile = s3d.poly(
        [
            (-width / 2, 0),
            (width / 2, 0),
            (width / 2, height - radius),
            s3d.arc(center=(width / 2 - radius, height - radius), r=radius, start=0, end=90),
            (-width / 2, height),
        ]
    )
    return s3d.at(s3d.extrude("flange", profile, thickness), rx=90)
