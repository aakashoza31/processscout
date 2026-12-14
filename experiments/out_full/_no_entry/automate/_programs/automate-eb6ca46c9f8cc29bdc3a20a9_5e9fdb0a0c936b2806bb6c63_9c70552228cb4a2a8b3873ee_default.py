import math
import sand3d as s3d


def sliding_fluted_grip():
    lower_grip = lower_grip_body()
    upper_grip = grip(lower_grip, "upper_grip", x=-0.02, y=-0.05, z=93.35)
    return s3d.assembly("sliding_fluted_grip", lower_grip, upper_grip, lower_grip=lower_grip, upper_grip=upper_grip)


def grip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_grip = s3d.at(upper_grip_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", upper_grip, frame, kind="prismatic", range=(-46.7, 0))
    return upper_grip


def lower_grip_body():
    fluted_grip_1 = s3d.transform(fluted_grip("fluted_grip_1"), x=-0.02, y=-0.05, z=23.36)
    return s3d.group("lower_grip", fluted_grip_1)


def upper_grip_body(name):
    piece = s3d.transform(fluted_grip(f"{name}_piece"), z=-23.33, rx=180, rz=180)
    return s3d.group(name, piece)


def fluted_grip(
    name,
    diameter=80.46,
    height=41.32,
    top=23.33,
    bore_d=68.26,
    bore_depth=35.1,
    shaft_length=36.03,
    flute_count=25,
    flute_d=8,
    flute_tip=5.07,
    flute_radius=38.93,
    flute_length=27.94,
    underside=37.46,
    step=1.5,
    rim_step=2.22,
    bevel_angle=37.64,
    pad_width=12,
    pad_length=32,
):
    bottom = top - height
    shoulder = top - shaft_length
    outer_radius = diameter / 2 - (shoulder - bottom) * math.tan(math.radians(bevel_angle))
    profile = s3d.poly(
        [
            (0, bottom + step),
            (underside / 2, bottom + step),
            (underside / 2 + step / math.tan(math.radians(47.5)), bottom),
            (outer_radius, bottom),
            (diameter / 2, shoulder),
            (diameter / 2, top),
            (0, top),
        ]
    )
    body = s3d.revolve(name, profile)
    add_flutes(body, flute_count, flute_radius, flute_d, flute_tip, flute_length, top)
    underside_reliefs(body, pad_width, pad_length, flute_radius, bottom, rim_step)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Z"), depth=bore_depth)
    return body


def add_flutes(body, count, radius, diameter, tip, length, top):
    rib = s3d.cone("flute", tip, length, d2=diameter)
    ribs = s3d.at(rib, on=s3d.ring(count, radius, start=90), z=top - length)
    s3d.join(body, ribs)


def underside_reliefs(body, width, length, radius, bottom, depth):
    tool = s3d.extrude("relief", s3d.slot(length, width), depth)
    tools = s3d.at(tool, on=s3d.ring(6, radius, start=90), z=bottom)
    s3d.cut(body, tools)
