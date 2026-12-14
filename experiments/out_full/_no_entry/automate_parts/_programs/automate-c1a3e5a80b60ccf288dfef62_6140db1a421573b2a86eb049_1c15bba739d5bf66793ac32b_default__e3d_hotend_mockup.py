import math

import sand3d as s3d


def e3d_hotend_mockup_alone():
    b0 = e3d_hotend_mockup_body()
    return s3d.assembly("e3d_hotend_mockup_alone", b0)


def e3d_hotend_mockup_body():
    return s3d.group(
        "e3d_hotend_mockup_body",
        s3d.transform(e3d_hotend_mockup("e3d_hotend_mockup"), x=0, y=0, z=11.15, rx=0, ry=0, rz=0),
    )


def e3d_hotend_mockup(
    name,
    length=62.3,
    width=26.65,
    height=22.3,
    pitch=2.5,
    fin_t=1,
    block_w=20,
    block_l=11.5,
    block_h=16,
    axis_x=2.175,
):
    end = length / 2
    block_front = -13.65
    first = block_front + 2 + fin_t / 2
    part = s3d.at(
        s3d.extrude(name, s3d.rect(block_w, block_l, chamfer=0.5), block_h, both=True),
        x=axis_x - 5.5,
        y=block_front - block_l / 2,
    )
    part = hub_stack(part, axis_x, first + fin_t / 2, pitch, pitch - fin_t, 14)
    fins = s3d.at(
        s3d.extrude("fins", s3d.circle(height), fin_t, both=True),
        on=s3d.grid(1, 11, 0, pitch, on=s3d.Frame((axis_x, first + 5 * pitch, 0))),
        rx=90,
    )
    part = s3d.join(part, fins)
    part = axial_step(part, "heatbreak", axis_x, block_front, 2, 3)
    part = axial_step(part, "collar", axis_x, 14.35, 3, 16)
    part = axial_step(part, "groove", axis_x, 17.35, 10, 12)
    part = axial_step(part, "end_flange", axis_x, 27.35, end - 27.35, 16)
    part = axial_step(part, "rear_neck", axis_x, -26.15, 1, 5)
    hexagon = s3d.at(s3d.extrude("hex", s3d.polygon(6, 8), 3), x=axis_x, y=-26.15, rx=90)
    tip = s3d.at(s3d.cone("tip", 5, 2, d2=0.5), x=axis_x, y=-29.15, rx=90)
    part = s3d.join(part, hexagon, tip)
    return drill_details(part, axis_x, end, block_h, width)


def axial_step(part, name, x, y, length, diameter):
    tool = s3d.at(s3d.extrude(name, s3d.circle(diameter), length), x=x, y=y + length, rx=90)
    return s3d.join(part, tool)


def hub_stack(part, x, start, pitch, thickness, diameter):
    for i in range(10):
        part = axial_step(part, "hub", x, start + i * pitch, thickness, diameter - i * 0.5)
    return part


def drill_details(part, x, end, block_h, width):
    part = s3d.hole(part, 8, depth=6.5, on=s3d.Frame((x, end, 0), normal=(0, 1, 0)))
    part = s3d.hole(part, 6.05, on=s3d.Frame((x - 7, -21.15, block_h / 2)))
    part = s3d.pocket(
        part, s3d.rect(8, 2), depth=block_h, on=s3d.Frame((x - 13, -21.15, block_h / 2))
    )
    part = s3d.hole(part, 3, depth=8, on=s3d.Frame((-width / 2, -23.65, 0), normal=(-1, 0, 0)))
    part = s3d.hole(part, 3, depth=8, on=s3d.Frame((-width / 2, -16.9, 0), normal=(-1, 0, 0)))
    return part
