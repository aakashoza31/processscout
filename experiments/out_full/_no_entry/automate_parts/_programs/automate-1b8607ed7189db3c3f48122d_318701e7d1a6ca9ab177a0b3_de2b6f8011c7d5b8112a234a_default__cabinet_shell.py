import math

import sand3d as s3d


def cabinet_shell_alone():
    b0 = cabinet_shell_body()
    return s3d.assembly("cabinet_shell_alone", b0)


def cabinet_shell_body():
    return s3d.group(
        "cabinet_shell_body",
        s3d.transform(cabinet_shell("cabinet_shell"), x=0, y=0, z=1275, rx=0, ry=0, rz=0),
    )


def cabinet_shell(
    name,
    w=1970,
    d=2360,
    h=2550,
    wall=300,
    step_width=830,
    step_depth=240,
    door_width=700,
    door_height=2000,
    door_offset=15,
):
    outer = stepped_plan(w, d, step_width, step_depth)
    body = s3d.extrude(name, outer, h, both=True)
    inner = stepped_plan(w - 2 * wall, d - 2 * wall, step_width, step_depth)
    body = s3d.pocket(body, inner, depth=h, on=s3d.Frame((0, 0, h / 2)))
    return doorway(body, door_width, door_height, wall, door_offset, d, h)


def stepped_plan(w, d, step_width, step_depth):
    return s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2 + step_width, d / 2),
            (-w / 2 + step_width, d / 2 - step_depth),
            (-w / 2, d / 2 - step_depth),
        ]
    )


def doorway(body, width, height, depth, offset, d, h):
    frame = s3d.Frame((offset, -d / 2, (height - h) / 2), normal=(0, -1, 0), up=(0, 0, 1))
    return s3d.pocket(body, s3d.rect(width, height), depth=depth, on=frame)
