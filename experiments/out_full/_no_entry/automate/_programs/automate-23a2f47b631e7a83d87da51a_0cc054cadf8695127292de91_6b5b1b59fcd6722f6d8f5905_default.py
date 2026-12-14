import math
import sand3d as s3d


def lever_mechanism():
    base = base_body()
    lever = spinning_lever(base, "lever", x=-63.62, y=2.9, z=30.89, rx=76.92, ry=-1.03, rz=-8.97)
    return s3d.assembly("lever_mechanism", base, lever)


def spinning_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def base_body():
    pivot_bracket_piece = s3d.transform(
        pivot_bracket("pivot_bracket_piece"), x=-59.69, y=10.78, z=27.71, rx=-19.48, ry=-47.26, rz=5.35
    )
    channel_base_piece = s3d.transform(
        channel_base("channel_base_piece"), x=4.99, y=-0.44, z=24.41, rx=-13.08, ry=-1.03, rz=-8.97
    )
    pivot_pin_piece = s3d.transform(
        pivot_pin("pivot_pin_piece"), x=-52.43, y=10.45, z=31.34, rx=-15.51, ry=-48.39, rz=0
    )
    return s3d.group("base", pivot_bracket_piece, channel_base_piece, pivot_pin_piece)


def lever_body(name):
    piece = s3d.transform(operating_lever(f"{name}_piece"), x=60.37, y=29.46, z=-8.9, rx=-90, ry=0, rz=15.29)
    return s3d.group(name, piece)


def pivot_bracket(
    name, w=24.4, d=17.4, h=17.26, spine=9, gap=10, bore=3, pitch=9, nut_d=6.5, nut_depth=3, pin_d=4, pin_x=7.55
):
    inner_x = -w / 2 + spine
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, -gap / 2),
            (inner_x, -gap / 2),
            (inner_x, gap / 2),
            (w / 2, gap / 2),
            (w / 2, h / 2),
            (-w / 2, h / 2),
        ]
    )
    part = s3d.extrude(name, profile, d, both=True, on=s3d.Frame(normal=(0, -1, 0)))
    mounting_holes(part, w, spine, bore, pitch, nut_d, nut_depth)
    pivot_holes(part, h, gap, pin_d, pin_x)
    return part


def mounting_holes(part, w, spine, bore, pitch, nut_d, nut_depth):
    rear = s3d.Frame(origin=(-w / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(part, bore, depth=spine, on=s3d.grid(2, 1, pitch, on=rear))
    front = s3d.Frame(origin=(-w / 2 + spine, 0, 0), normal=(1, 0, 0))
    s3d.pocket(part, s3d.polygon(6, nut_d), depth=nut_depth, on=s3d.grid(2, 1, pitch, on=front))


def pivot_holes(part, h, gap, pin_d, pin_x):
    s3d.hole(part, pin_d, depth=(h - gap) / 2, on=s3d.Frame(origin=(pin_x, 0, h / 2)))
    s3d.hole(part, pin_d, depth=(h - gap) / 2, on=s3d.Frame(origin=(pin_x, 0, -h / 2), normal=(0, 0, -1)))


def channel_base(
    name,
    length=148.33,
    width=37.9,
    height=33.5,
    wall=2.4,
    radius=12.4,
    web_top=11.83,
    web_bottom=9.43,
    axis_z=-2.97,
    upper_outer=8.95,
    upper_inner=7.35,
    lower_inner=6.55,
):
    top = height - 14.17
    bottom = top - height
    r = width / 2
    outline = s3d.poly(
        [
            (-upper_outer, top),
            (-upper_inner, top),
            (-upper_inner, web_top),
            (upper_inner, web_top),
            (upper_inner, top),
            (upper_outer, top),
            (upper_outer, web_top),
            (r - radius + wall, web_bottom),
            (r - radius + wall, axis_z),
            s3d.arc(center=(r, axis_z), r=radius - wall, start=180, end=270),
            (r, bottom),
            (r - radius / 2, bottom),
            s3d.arc(center=(r, axis_z), r=radius, start=240, end=180),
            (lower_inner, web_bottom),
            (-lower_inner, web_bottom),
            (-lower_inner, axis_z),
            s3d.arc(center=(-r, axis_z), r=radius, start=0, end=-60),
            (-r, bottom),
            (-r, axis_z - radius + wall),
            s3d.arc(center=(-r, axis_z), r=radius - wall, start=270, end=360),
            (-upper_outer, web_top),
        ]
    )
    base = s3d.extrude(name, outline, length, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    end_details(base, length, upper_outer, wall, bottom, top, web_top)
    side_pads(base, 26, upper_outer, web_top, axis_z)
    channel_base_mounting_holes(base, length, width, bottom)
    return base


def end_details(base, length, half_width, t, bottom, top, web_top):
    setback = 9
    tool = s3d.at(
        s3d.box("rail setback", setback, half_width * 2 + t, top - web_top),
        on=s3d.grid(2, 1, length - setback),
        z=web_top,
    )
    s3d.cut(base, tool)
    cap = s3d.at(s3d.box("closed end", t, half_width * 2, top - bottom), x=length / 2 - t / 2, z=bottom)
    s3d.join(base, cap)
    cap = s3d.at(s3d.box("bored end", t, half_width * 2, web_top - bottom), x=-length / 2 + t / 2, z=bottom)
    s3d.hole(cap, 12.6, on=s3d.Frame(origin=(-length / 2, 0.05, -6.27), normal=(-1, 0, 0)))
    s3d.join(base, cap)
    barrel = s3d.at(s3d.extrude("hinge", s3d.circle(8.8), half_width * 2, both=True), x=-length / 2 + 6, z=5.83, rx=90)
    s3d.join(base, barrel)
    s3d.hole(base, 4, on=s3d.Frame(origin=(-length / 2 + 6, -half_width, 5.83), normal=(0, -1, 0)))


def side_pads(base, pad_length, half_width, top, axis_z):
    pad = s3d.at(s3d.box("side pad", pad_length, 1.4, top - axis_z), x=pad_length / 2, y=half_width + 0.5, z=axis_z)
    s3d.join(base, pad, s3d.transform(s3d.copy(pad), mirror="y"))


def channel_base_mounting_holes(base, length, width, bottom):
    s3d.hole(base, 4, on=s3d.grid(2, 2, length / 2, width - 9.6).move(z=bottom))


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.0), 28.0, both=True))


def operating_lever(
    name,
    length=152,
    width=30,
    height=35,
    head_length=30,
    arm_width=18,
    arm_depth=10,
    cheek=6,
    bend_radius=23.335,
    pivot_d=3,
):
    top = height / 2
    root = -length / 2
    arm_length = length - head_length + arm_depth
    arm = s3d.extrude(name, s3d.rect(arm_length, arm_width, r=3), arm_depth, both=True)
    arm = s3d.at(arm, x=(head_length - arm_depth) / 2, z=top - arm_depth / 2)
    arm = underside_channel(arm, arm_length - arm_depth, arm_width - 4.8, 4, top - arm_depth)
    cap = s3d.at(
        s3d.extrude("cap", s3d.rect(head_length, width), arm_depth, both=True),
        x=root + head_length / 2,
        z=top - arm_depth / 2,
    )
    side = fork_cheek(root, width, height, head_length, cheek, bend_radius, pivot_d)
    twin = s3d.transform(s3d.copy(side), mirror="y")
    arm = s3d.join(arm, cap, side, twin)
    arm = s3d.hole(arm, 4, on=s3d.Frame((length / 2 - 6, 0, top)), depth=arm_depth)
    arm = s3d.hole(arm, 4.5, on=s3d.grid(2, 1, 4.5).move(x=root + 8.5, z=top), depth=arm_depth)
    arm = s3d.pocket(arm, s3d.rect(5, 6.5), depth=arm_depth, on=s3d.Frame((root + 20, 0, top)))
    return arm


def underside_channel(ob, length, width, depth, bottom):
    return s3d.pocket(ob, s3d.rect(length, width), depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))


def fork_cheek(root, width, height, head_length, thickness, radius, bore):
    side = s3d.extrude("cheek", s3d.rect(head_length, height, r=5), thickness, both=True)
    side = s3d.at(side, rx=90, x=root + head_length / 2, y=width / 2 - thickness / 2)
    side = s3d.hole(side, radius * 2, on=s3d.Frame((root + 38.33, width / 2, -height / 2 + 5), normal=(0, 1, 0)))
    side = s3d.hole(side, bore, on=s3d.Frame((root + 10, width / 2, -height / 2 + 5), normal=(0, 1, 0)))
    return side
