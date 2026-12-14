import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=55.74, rx=0, ry=0, rz=0),
    )


def part_c(
    name,
    w=30.06,
    length=156.56,
    height=111.49,
    barrel_d=26.07,
    grip_d=27.52,
    bottom=-50.92,
    deck=15.5,
    axis_z=35.55,
    window_start=-31.46,
    window_end=38.74,
):
    r = barrel_d / 2
    shoulder = axis_z + 2.32
    flat = w / 2 - r
    br = 5
    bx = w / 2 - br
    outline = s3d.poly(
        [
            (-bx, deck),
            (bx, deck),
            s3d.arc(center=(bx, deck + br), r=br, start=270, end=360),
            (w / 2, shoulder),
            s3d.arc(center=(flat, shoulder), r=r, start=0, end=90),
            (-flat, shoulder + r),
            s3d.arc(center=(-flat, shoulder), r=r, start=90, end=180),
            (-w / 2, deck + br),
            s3d.arc(center=(-bx, deck + br), r=br, start=180, end=270),
        ]
    )
    receiver = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    grip_depth = grip_d + 13.48
    grip = s3d.loft(
        "grip",
        s3d.station(bottom, w, grip_depth, y=grip_depth, n=2.5),
        s3d.station(deck, w, grip_depth, y=19, n=2.5),
    )
    s3d.join(receiver, grip)
    add_guard(receiver, deck)
    cut_window(receiver, start=window_start, end=window_end, low=26.55, high=44.55, width=w)
    lower_slot = s3d.at(s3d.extrude("rail_slot", s3d.rect(9, 60), 26.55 - deck), y=4.24, z=deck)
    s3d.cut(receiver, lower_slot)
    s3d.hole(receiver, 9, on=s3d.Frame((0, length / 2, axis_z), (0, 1, 0)))
    s3d.hole(receiver, 15, depth=10, on=s3d.Frame((0, length / 2, axis_z), (0, 1, 0)))
    s3d.hole(receiver, 2.6, on=s3d.Frame((w / 2, 21.84, 22.46), (1, 0, 0)))
    add_sight(receiver, length, height, shoulder + r)
    notch_profile = s3d.poly(
        [(59, shoulder + r), (65, 44.55), (69, 44.55), (69, height / 2), (59, height / 2)]
    )
    notch = s3d.at(s3d.extrude("notch", notch_profile, w * 2, both=True), rx=90, rz=90)
    s3d.cut(receiver, notch)
    trigger_void = s3d.at(
        s3d.extrude("trigger_relief", s3d.rect(12, 30), deck + 2.35), y=19, z=-2.35
    )
    s3d.cut(receiver, trigger_void)
    return receiver


def cut_window(ob, start, end, low, high, width):
    tool = s3d.at(
        s3d.extrude("window", s3d.rect(width * 2, end - start), high - low),
        y=(start + end) / 2,
        z=low,
    )
    s3d.cut(ob, tool)


def add_guard(ob, deck, back=-47.81, base=-13.32, t=4.5):
    outline = s3d.poly(
        [
            (back, deck),
            (back, base + t),
            (back + t, base),
            (10, base),
            (10, base + t),
            (back + 2 * t, base + t),
            s3d.tangent_arc((back + t, base + 2 * t)),
            (back + t, deck),
        ]
    )
    guard = s3d.extrude("guard", outline, 12, both=True)
    guard = s3d.at(guard, rx=90, rz=90)
    s3d.join(ob, guard)


def add_sight(ob, length, height, roof, t=2.6):
    sight = s3d.at(s3d.box("sight", t, t * 2, height / 2 - roof), y=-length / 2 + t, z=roof)
    s3d.join(ob, sight)
