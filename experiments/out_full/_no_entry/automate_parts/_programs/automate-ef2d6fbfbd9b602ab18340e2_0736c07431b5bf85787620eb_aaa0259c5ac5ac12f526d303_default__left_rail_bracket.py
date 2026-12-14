import math

import sand3d as s3d


def left_rail_bracket_alone():
    b0 = left_rail_bracket_body()
    return s3d.assembly("left_rail_bracket_alone", b0)


def left_rail_bracket_body():
    return s3d.group(
        "left_rail_bracket_body",
        s3d.transform(left_rail_bracket("left_rail_bracket"), x=0, y=0, z=45.5, rx=0, ry=0, rz=0),
    )


def left_rail_bracket(
    name,
    w=25,
    length=120,
    h=91,
    upper_h=30,
    step=5,
    pitch=90,
    mount_d=9,
    counter_d=14.5,
    counter_depth=9,
    small_d=5,
    bottom_d=6.8,
    bottom_depth=25.75,
    small_depth=20,
    drill_angle=118,
):
    lower_h = h - upper_h
    lower = s3d.at(s3d.extrude(name, s3d.rect(w, length), lower_h, both=True), z=-upper_h / 2)
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(w - step, length), upper_h, both=True),
        x=step / 2,
        z=lower_h / 2,
    )
    s3d.join(lower, upper)
    mount_frame = s3d.Frame((w / 2, 0, lower_h / 2), normal=(1, 0, 0), up=(0, 0, 1))
    mounting_holes(lower, mount_d, counter_d, counter_depth, pitch, mount_frame)
    s3d.hole(lower, small_d, on=mount_frame, depth=w - step)
    bottom_frame = s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1))
    blind_drill(lower, small_d, small_depth, bottom_frame, drill_angle)
    blind_drill(
        lower,
        bottom_d,
        bottom_depth,
        s3d.grid(2, 1, pitch, on=bottom_frame.turn(rz=90)),
        drill_angle,
    )
    return lower


def mounting_holes(part, diameter, counter_diameter, counter_depth, pitch, frame):
    return s3d.hole(
        part, diameter, on=s3d.grid(2, 1, pitch, on=frame), cbore=(counter_diameter, counter_depth)
    )


def blind_drill(part, diameter, depth, frames, angle):
    s3d.hole(part, diameter, depth=depth, on=frames)
    tip_h = diameter / 2 / math.tan(math.radians(angle / 2))
    tip = s3d.cone("drill_point", diameter, tip_h)
    tip = s3d.at(tip, rx=180, z=-depth)
    return s3d.cut(part, s3d.at(tip, on=frames))
