import math
import sand3d as s3d


def curved_jaw_clamp():
    part_c = part_c_body()
    sliding_pivot = pivot(part_c, "sliding_pivot", x=-21.76, y=-0.86, z=81.79, ry=90)
    lower_hinge_carriage = hinge_carriage(part_c, "lower_hinge_carriage", x=-17.49, y=-0.86, z=81.79, ry=-90)
    part_f_body = release_lever(lower_hinge_carriage, "part_f_body", x=3.17, y=47.34, z=-17.5, rz=90)
    handle_carriage = handle(lower_hinge_carriage, "handle_carriage", x=-2.5, y=165.41, z=-17.5, ry=-90, rz=90)
    return s3d.assembly("curved_jaw_clamp", part_c, sliding_pivot, lower_hinge_carriage, part_f_body, handle_carriage)


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_pivot = s3d.at(sliding_pivot_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_pivot, frame, kind="prismatic", range=(-0.2, 35.3))
    return sliding_pivot


def hinge_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_hinge_carriage = s3d.at(lower_hinge_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lower_hinge_carriage, frame, kind="prismatic", range=(-0.5, 4.5))
    s3d.joint(f"{name}_spin", lower_hinge_carriage, frame, kind="continuous")
    return lower_hinge_carriage


def release_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_f_body = s3d.at(part_f_body_fn(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_f_body, frame, kind="continuous")
    return part_f_body


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_carriage = s3d.at(handle_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", handle_carriage, frame, kind="prismatic", range=(0, 36.3))
    return handle_carriage


def part_c_body():
    pivot_bushing_1 = s3d.transform(pivot_bushing("pivot_bushing_1"), x=-16.28, y=-7.2, z=91.14)
    pivot_axle = s3d.transform(rod("pivot_axle", d=4, length=39), x=-2.46, y=-0.86, z=81.79)
    upper_clamp_jaw_piece = s3d.transform(
        upper_clamp_jaw("upper_clamp_jaw"), x=0.54, y=-103.89, z=54.81, rx=-0.03, rz=180
    )
    lower_clamp_jaw_piece = s3d.transform(
        lower_clamp_jaw("lower_clamp_jaw"), x=0.54, y=-104.77, z=35.9, rx=-0.03, rz=180
    )
    upper_hinge_block_piece = s3d.transform(upper_hinge_block("upper_hinge_block"), x=0.54, y=-12.64, z=81.79)
    spacer_wheel_piece = s3d.transform(spacer_wheel("spacer_wheel"), x=14.54, y=-0.86, z=81.79)
    return s3d.group(
        "part_c_body",
        pivot_bushing_1,
        pivot_axle,
        upper_clamp_jaw_piece,
        lower_clamp_jaw_piece,
        upper_hinge_block_piece,
        spacer_wheel_piece,
    )


def sliding_pivot_body(name):
    piece = s3d.transform(pivot_bushing(f"{name}_piece"), z=2.25, ry=90)
    return s3d.group(name, piece)


def lower_hinge_carriage_body(name):
    hinge_pin = s3d.transform(rod(f"{name}_hinge_pin", d=2.9, length=35), x=3.17, y=47.34, z=-17.5, ry=90)
    lower_hinge_block_piece = s3d.transform(lower_hinge_block(f"{name}_lower_hinge_block"), y=19.28, z=-17.5, ry=90)
    return s3d.group(name, hinge_pin, lower_hinge_block_piece)


def part_f_body_fn(name):
    piece = s3d.transform(part_f(f"{name}_piece"), x=-2.25, y=-10.09, ry=90, rz=-90)
    return s3d.group(name, piece)


def handle_carriage_body(name):
    piece = s3d.transform(three_rod_handle(f"{name}_piece"), y=0.12, z=74, rx=-90, rz=180)
    return s3d.group(name, piece)


def pivot_bushing(name, thickness=4.5, diameter=25.07, bore_d=4):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), ry=90)
    body = s3d.fillet(body, 2, edges="top bottom")
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+X"))
    return body


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def upper_clamp_jaw(name, width=35, depth=121.09, height=88.96, edge_radius=5):
    profile = jaw_outline(depth, height, width, edge_radius)
    jaw = s3d.extrude(name, profile, width, both=True)
    jaw = round_rims(jaw, edge_radius)
    return s3d.at(jaw, rx=90, rz=90, z=-height / 2)


def jaw_outline(depth, height, width, radius):
    y0 = -depth / 2
    bottom = height - width
    tip = (depth / 2 - radius, radius / 2)
    return s3d.poly(
        [
            (y0, bottom + radius),
            (y0, height - radius),
            s3d.tangent_arc((y0 + radius, height)),
            s3d.spline(
                [
                    (y0 + radius, height),
                    (-depth / 4, height - radius / 2),
                    (0, height - 1.5 * radius),
                    (depth / 4, height * 0.73),
                    (depth * 0.43, height * 0.40),
                    (depth / 2 - 2, height * 0.16),
                    tip,
                ]
            ),
            s3d.spline(
                [
                    tip,
                    (depth * 0.34, height * 0.09),
                    (depth * 0.27, height * 0.16),
                    (depth * 0.18, height * 0.42),
                    (depth * 0.12, height * 0.51),
                    (0, height * 0.64),
                    (-depth / 4, height * 0.68),
                    (y0 + 2 * radius, bottom),
                ]
            ),
            (y0 + radius, bottom),
            s3d.tangent_arc((y0, bottom + radius)),
        ]
    )


def round_rims(jaw, radius):
    return s3d.fillet(jaw, radius, edges="top bottom")


def lower_clamp_jaw(name, width=35, length=107.45, height=71.77, end_trim=2.45):
    jaw = s3d.extrude(
        name, s3d.poly([s3d.spline([(-height * (0.90 - 0.5), length * (0 - 0.5)), (0, 0)])]), width, both=True
    )
    jaw = s3d.extrude(name, lower_clamp_jaw_jaw_outline(length - end_trim, height - end_trim / 2.5), width, both=True)
    jaw = lower_clamp_jaw_round_rims(jaw, width / 10)
    return s3d.at(jaw, ry=90, y=1.1, z=1)


def lower_clamp_jaw_jaw_outline(length, height):
    def point(y, z):
        return (-height * (z - 0.5), length * (y - 0.5))

    outer = [
        point(0, 0.90),
        point(0.23, 0.99),
        point(0.45, 0.95),
        point(0.63, 0.78),
        point(0.75, 0.48),
        point(0.83, 0.26),
        point(1, 0.15),
    ]
    inner = [
        outer[-1],
        point(0.84, 0.035),
        point(0.65, 0.035),
        point(0.69, 0.26),
        point(0.66, 0.51),
        point(0.53, 0.75),
        point(0.34, 0.87),
        outer[0],
    ]
    return s3d.poly([s3d.spline(outer), s3d.spline(inner)])


def lower_clamp_jaw_round_rims(jaw, radius):
    return s3d.fillet(jaw, radius, edges="top bottom")


def part_f(name, thickness=4.9, width=10.38, height=30.49, bore_d=4, bore_y=2.25, bore_z=-10.09):
    outline = lever_outline(width, height)
    body = s3d.at(s3d.extrude(name, outline, thickness, both=True), ry=90)
    s3d.hole(body, bore_d, on=s3d.Frame((thickness / 2, bore_y, bore_z), normal=(1, 0, 0)))
    return body


def lever_outline(width, height):
    return s3d.spline(
        [
            (-height * 0.5, -width * 0.25),
            (-height * 0.43, -width * 0.36),
            (-height * 0.27, -width * 0.39),
            (0, -width * 0.38),
            (height * 0.18, -width * 0.40),
            (height * 0.36, -width * 0.5),
            (height * 0.44, -width * 0.44),
            (height * 0.5, -width * 0.15),
            (height * 0.48, width * 0.13),
            (height * 0.42, width * 0.38),
            (height * 0.35, width * 0.5),
            (height * 0.23, width * 0.45),
            (-height * 0.30, 0),
            (-height * 0.46, -width * 0.16),
        ],
        closed=True,
    )


def upper_hinge_block(
    name,
    w=35,
    base_depth=25,
    lug_length=17.5,
    lug_y=11.78,
    rear_y=-30.72,
    edge_r=5,
    bore_d=14,
    pilot_d=4.1,
    mount_d=8.2,
    pattern_d=3.5,
    pattern_r=9.77,
    web=7.5,
    small_depth=6.5,
):
    block = s3d.at(s3d.extrude(name, s3d.rect(w, base_depth), w, both=True), y=rear_y + base_depth / 2)
    block = s3d.fillet(block, edge_r)
    lug = hinge_lug("lug", w, lug_length, lug_y, rear_y + edge_r, edge_r)
    block = s3d.join(block, lug)
    block = mounting_bore(block, mount_d, rear_y, base_depth - bore_d / 2)
    return lug_bores(block, bore_d, pilot_d, pattern_d, pattern_r, lug_y, lug_length, web, small_depth)


def hinge_lug(name, diameter, length, center_y, start_y, radius_edge):
    radius = diameter / 2
    outline = s3d.poly(
        [
            (start_y, -radius),
            (center_y, -radius),
            s3d.arc(center=(center_y, 0), r=radius, start=-90, end=90),
            (start_y, radius),
        ]
    )
    lug = s3d.extrude(name, outline, length)
    lug = s3d.fillet(lug, radius_edge, edges="top bottom")
    return s3d.at(lug, rx=90, rz=90)


def mounting_bore(ob, diameter, rear, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.Frame((0, rear, 0), normal=(0, -1, 0)))


def lug_bores(ob, diameter, pilot, small, pitch_radius, center_y, length, web, small_depth):
    ob = s3d.hole(ob, diameter, depth=length - web, on=s3d.Frame((length, center_y, 0), normal=(1, 0, 0)))
    face = s3d.Frame((0, center_y, 0), normal=(-1, 0, 0))
    ob = s3d.hole(ob, pilot, depth=web, on=face)
    return s3d.hole(ob, small, depth=small_depth, on=s3d.ring(8, pitch_radius, on=face))


def lower_hinge_block(
    name,
    w=35,
    d=40,
    h=35,
    radius=5,
    body_y=18.22,
    axle_y=-19.28,
    slot_w=5,
    slot_l=25,
    slot_floor=1.5,
    bore_d=8.6,
    pin_d=4,
    pin_recess=10.15,
    pin_z=3.17,
    axle_d=4.5,
    index_d=3.7,
    index_r=9.78,
    index_depth=6.5,
):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True), y=body_y)
    s3d.fillet(body, radius, edges="top bottom")
    web = hinge_web(w, h, radius, axle_y, body_y - d / 2 + radius)
    s3d.join(body, web)
    hinge_slot(body, slot_w, slot_l, h, body_y + slot_w / 2, slot_floor)
    longitudinal_bore(body, bore_d, w, body_y + d / 2, -slot_w / 2)
    cross_pin_hole(body, pin_d, -w / 2, body_y + d / 2 - pin_recess, pin_z)
    index_holes(body, axle_d, index_d, index_r, index_depth, axle_y)
    return body


def hinge_web(w, h, radius, axle_y, end_y):
    outline = s3d.poly(
        [(-h / 2, end_y), (-h / 2, axle_y), s3d.arc(center=(0, axle_y), r=h / 2, start=180, end=360), (h / 2, end_y)]
    )
    web = s3d.extrude("web", outline, w / 2)
    s3d.fillet(web, radius, edges="top bottom")
    return s3d.at(web, x=-w / 2, ry=90)


def hinge_slot(body, width, length, height, y, floor):
    tool = s3d.at(s3d.box("slot", width, length, height), y=y, z=floor)
    return s3d.cut(body, tool)


def longitudinal_bore(body, diameter, depth, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, y, z), normal=(0, 1, 0)), depth=depth)


def cross_pin_hole(body, diameter, x, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((x, y, z), normal=(-1, 0, 0)))


def index_holes(body, axle_d, diameter, pitch_radius, depth, y):
    face = s3d.Frame((0, y, 0), normal=(1, 0, 0))
    s3d.hole(body, axle_d, on=face)
    return s3d.hole(body, diameter, on=s3d.ring(8, pitch_radius, on=face), depth=depth)


def three_rod_handle(
    name,
    width=100.01,
    length=148.01,
    height=8.36,
    bar_depth=8,
    corner=2,
    rod_d=4.05,
    pitch=44.38,
    rod_length=100,
    grip_d=8.6,
    grip_length=42,
    groove_width=5.1,
    groove_floor=0.76,
):
    mid_z = 0.12
    bar_y = -30
    bar_height = height - 0.26
    bar = s3d.extrude(name, s3d.rect(bar_height, bar_depth, r=corner), width, both=True)
    bar = s3d.at(bar, ry=90, y=bar_y, z=mid_z)
    rods = make_rods(rod_d, rod_length, pitch, length / 2 - rod_length / 2, mid_z)
    grip = make_grip(grip_d, grip_length, groove_width, groove_floor, -length / 2 + grip_length / 2, mid_z)
    return s3d.join(bar, rods, grip)


def make_rods(d, length, pitch, y, z):
    rods = s3d.extrude("rods", s3d.circle(d), length, both=True)
    return s3d.at(rods, on=s3d.grid(3, 1, pitch), rx=90, y=y, z=z)


def make_grip(d, length, groove_width, floor, y, z):
    grip = s3d.at(s3d.extrude("grip", s3d.circle(d), length, both=True), rx=90, y=y, z=z)
    return s3d.pocket(grip, s3d.rect(groove_width, length), depth=d / 2 + z - floor, on=s3d.bbox(grip, "+Z"))


def spacer_wheel(name):
    ob = s3d.extrude(name, s3d.circle(12.5), 5.0, both=True)
    s3d.hole(ob, 4.0)
    return s3d.at(ob, ry=90)
