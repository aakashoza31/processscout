import math
import sand3d as s3d


def vertical_linear_guide():
    fixed_supports = fixed_supports_body()
    rotating_rod = rod(fixed_supports, "rotating_rod", x=1.28, z=12.04, rx=180)
    moving_carriage = carriage(rotating_rod, "moving_carriage", z=-148.15, rx=180, rz=-90)
    return s3d.assembly(
        "vertical_linear_guide",
        fixed_supports,
        rotating_rod,
        moving_carriage,
        rotating_rod=rotating_rod,
        moving_carriage=moving_carriage,
    )


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_rod = s3d.at(rotating_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_rod, frame, kind="continuous")
    return rotating_rod


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-108, 102))
    return moving_carriage


def fixed_supports_body():
    end_bracket_1 = s3d.transform(end_bracket("end_bracket_1"), x=7.53, y=0, z=6.04, rx=0, ry=0, rz=90)
    end_bracket_2 = s3d.transform(end_bracket("end_bracket_2"), x=7.53, y=0, z=268.04, rx=180, ry=0, rz=-90)
    return s3d.group("fixed_supports", end_bracket_1, end_bracket_2)


def rotating_rod_body(name):
    piece = s3d.transform(guide_rod(f"{name}_piece"), x=0, y=0, z=-125, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def moving_carriage_body(name):
    piece = s3d.transform(sliding_block(f"{name}_piece"), x=0, y=6.25, z=-20.15, rx=0, ry=0, rz=90)
    return s3d.group(name, piece)


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 250.0, both=True))


def end_bracket(
    name, w=30, d=25, h=12, bore=4, front_bore=7.44, top_bore=8.5, wall=2.5, slot_h=7, pitch=18, rear_land=9
):
    radius = w / 2
    shoulder = d / 2 - radius
    outline = s3d.poly(
        [
            (-radius, -d / 2),
            (radius, -d / 2),
            (radius, shoulder),
            s3d.arc((0, shoulder), radius, start=0, end=180),
            (-radius, -d / 2),
        ]
    )
    plate = s3d.extrude(name, outline, h, both=True)
    plate = rear_relief(plate, w, d, slot_h, wall, pitch, rear_land, front_bore, top_bore)
    s3d.hole(plate, bore, depth=d / 2 - wall, on=s3d.grid(2, 1, pitch).move(y=-d / 2 + wall * 2).turn(rx=90))
    s3d.hole(plate, front_bore, depth=14.04, on=s3d.grid(2, 1, pitch).move(y=4.52).turn(rx=90))
    s3d.hole(plate, top_bore, depth=h - wall + 0.5, on=s3d.local(plate, 0, d / 4, h / 2))
    return plate


def rear_relief(plate, w, d, height, wall, pitch, land_d, front_d, top_d):
    tool = s3d.extrude("relief", s3d.rect(w - 2 * wall, d), height, both=True)
    rear_length = d / 2 - wall * 2
    rear = s3d.at(
        s3d.extrude("rear lands", s3d.circle(land_d), rear_length, both=True),
        on=s3d.grid(2, 1, pitch),
        y=-d / 2 + rear_length / 2,
        rx=90,
    )
    front_length = d - rear_length
    front = s3d.at(
        s3d.extrude("front lands", s3d.circle(front_d + 2 * wall), front_length, both=True),
        on=s3d.grid(2, 1, pitch),
        y=-d / 2 + rear_length + front_length / 2,
        rx=90,
    )
    center = s3d.at(s3d.extrude("center land", s3d.circle(top_d + 2 * wall), height, both=True), y=d / 4)
    s3d.cut(tool, rear, front, center)
    return s3d.cut(plate, tool)


def sliding_block(
    name,
    w=30,
    d=11.5,
    h=39.92,
    bottom_w=24,
    crown_d=79.83,
    bevel=0.5,
    bore_d=8.5,
    bore_x=-6.25,
    relief_offset=2,
    slot_root=2,
    slot_w=4,
    cross_d=4,
    cross_x=8.64,
    cross_z=12.84,
    screw_z=11,
):
    radius = crown_d / 2
    crown_edge = math.sqrt(radius**2 - (w / 2) ** 2)
    slope = (w - bottom_w) / 2 / crown_edge
    upper_w = bottom_w + 2 * slope * h
    outline = s3d.poly([(-bottom_w / 2, -h / 2), (bottom_w / 2, -h / 2), (upper_w / 2, h / 2), (-upper_w / 2, h / 2)])
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    body = s3d.chamfer(body, bevel, edges="top bottom")
    crown = s3d.at(s3d.extrude("crown", s3d.circle(crown_d), d, both=True), rx=90, z=-h / 2)
    crown = s3d.chamfer(crown, bevel, edges="top bottom")
    body = s3d.intersect(body, crown)
    slot_length = w / 2 - slot_root + 2 * bevel
    tool = s3d.at(
        s3d.extrude("fork opening", s3d.rect(slot_length, slot_w), h + 2 * bevel, both=True),
        x=slot_root + slot_length / 2,
    )
    body = s3d.cut(body, tool)
    body = axial_bores(body, bore_d, bore_x, relief_offset, h)
    body = transverse_holes(body, d, slot_w, cross_d, cross_x, cross_z, bevel)
    body = screw_hole(body, w, screw_z)
    return body


def axial_bores(body, diameter, x, offset, height):
    body = s3d.hole(body, diameter, on=s3d.Frame((x - offset, 0, height / 2)), depth=height / 2 - 0.04)
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, height / 2)), depth=height)


def transverse_holes(body, depth, slot_width, diameter, x, z, bevel):
    face = s3d.Frame((x, -depth / 2, z), normal=(0, -1, 0))
    body = s3d.hole(body, diameter, on=face, depth=(depth - slot_width) / 2, csk=(diameter + 2 * bevel, 90))
    other = s3d.Frame((x, depth / 2, z), normal=(0, 1, 0))
    return s3d.hole(body, diameter, on=other, depth=(depth - slot_width) / 2, csk=(diameter + 2 * bevel, 90))


def screw_hole(body, width, z):
    face = s3d.Frame((-width / 2, 0, z), normal=(-1, 0, 0))
    return s3d.hole(body, 3.5, on=face, depth=4, cbore=(7, 1))
