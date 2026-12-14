import math
import sand3d as s3d


def bar_clamp():
    part_e = part_e_body()
    sliding_carriage = carriage(part_e, "sliding_carriage", x=98.28, y=-17.27, z=38.08, rx=90)
    return s3d.assembly("bar_clamp", part_e, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-48.9, 14.2))
    return sliding_carriage


def part_e_body():
    left_jaw_piece = s3d.transform(left_jaw("part_e_left_jaw"), x=66.53, y=-12.21, z=38.08, rz=180)
    right_jaw_piece = s3d.transform(right_jaw("part_e_right_jaw"), x=212.58, y=-12.21, z=38.08, rx=180)
    clamp_bar_piece = s3d.transform(clamp_bar("part_e_clamp_bar"), x=139.55, y=-28.09, z=38.08)
    handle_knob_piece = s3d.transform(handle_knob("part_e_handle_knob"), x=-18.93, y=29.2, z=140.22, ry=-85, rz=-90)
    handle_rod_piece = s3d.transform(handle_rod("part_e_handle_rod"), x=-120.53, y=29.2, z=140.22, rz=90)
    guide_block_piece = s3d.transform(guide_block("part_e_guide_block"), x=180.83, y=-30.37, z=38.08, rx=90)
    wedge_piece = s3d.transform(wedge("part_e_wedge"), x=143.22, y=-31.5, z=28.33, rx=-90, ry=-60)
    return s3d.group(
        "part_e_body",
        left_jaw_piece,
        right_jaw_piece,
        clamp_bar_piece,
        handle_knob_piece,
        handle_rod_piece,
        guide_block_piece,
        wedge_piece,
    )


def sliding_carriage_body(name):
    piece = sliding_pin(f"{name}_piece")
    return s3d.group(name, piece)


def left_jaw(name="a left_jaw", w=19.05, d=101.6, h=76.2):
    jaw = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    notch = s3d.extrude("notch_tool", s3d.rect(w / 2, 19.05), h, both=True)
    notch = s3d.transform(notch, x=-w / 4, y=15.875)
    s3d.cut(jaw, notch)
    return jaw


def sliding_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 76.2, both=True))


def right_jaw(name, width=19.05, length=101.6, height=76.2):
    jaw = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    recess = s3d.extrude("recess", s3d.rect(width / 2, 19.05), height, both=True)
    recess = s3d.at(recess, x=-width / 4, y=15.875)
    s3d.cut(jaw, recess)
    return jaw


def clamp_bar(name, w=146.05, d=19.05, h=76.2, opening=25.4, pitch=41.275):
    bar = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(bar, opening, on=s3d.local(bar, x=-pitch, rx=90))
    square_opening(bar, opening, pitch, d)
    triangular_opening(bar, opening, d)
    return bar


def square_opening(bar, size, x, depth):
    s3d.pocket(bar, s3d.rect(size, size), depth=depth, on=s3d.local(bar, x=x, y=-depth / 2, rx=90))


def triangular_opening(bar, width, depth):
    radius = width / math.sqrt(3)
    triangle = s3d.extrude("triangle_tool", s3d.polygon(3, 2 * radius), depth * 2, both=True)
    triangle = s3d.transform(triangle, rz=90)
    triangle = s3d.transform(triangle, rx=90, z=(radius - width) / 2)
    s3d.cut(bar, triangle)


def handle_knob(
    name, diameter=44.45, height=76.2, bore_d=15.88, groove_radius=6.35, end_diameter=41.25, bore_depth=22.23
):
    r = diameter / 2
    h = height / 2
    bevel = (diameter - end_diameter) / 2
    groove_z = h / 2
    profile = s3d.poly(
        [
            (0, -h),
            (r - bevel, -h),
            (r, -h + bevel),
            (r, -groove_z - groove_radius),
            s3d.arc(center=(r, -groove_z), r=groove_radius, start=270, end=90),
            (r, groove_z - groove_radius),
            s3d.arc(center=(r, groove_z), r=groove_radius, start=270, end=90),
            (r, h - bevel),
            (r - bevel, h),
            (0, h),
        ]
    )
    ob = s3d.revolve(name, profile)
    knob_bore(ob, bore_d, bore_depth)
    return ob


def knob_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=s3d.local(ob, 0, -depth / 2, 0, 90, 0, 0), depth=depth)


def handle_rod(name, diameter=15.88, length=203.2):
    shaft_length = length - 3.17
    bevel = (diameter - 12.7) / 2
    rod = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    rod = s3d.transform(rod, rx=90)
    rod = s3d.chamfer(rod, bevel, edges="top bottom", angle=45)
    return rod


def guide_block(name):
    return s3d.extrude(name, s3d.rect(25.4, 25.4), 76.2, both=True)


def wedge(name, w=29.33, d=25.4, h=76.2):
    profile = s3d.poly([(-w / 2, -d / 2), (w / 2, -d / 2), (0, d / 2)])
    return s3d.extrude(name, profile, h, both=True)
