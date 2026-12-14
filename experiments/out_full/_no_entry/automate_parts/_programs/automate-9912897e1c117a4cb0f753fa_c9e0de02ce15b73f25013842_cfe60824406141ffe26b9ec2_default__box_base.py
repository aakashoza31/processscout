import math

import sand3d as s3d


def box_base_alone():
    b0 = box_base_body()
    return s3d.assembly("box_base_alone", b0)


def box_base_body():
    return s3d.group(
        "box_base_body",
        s3d.transform(box_base("box_base"), x=0, y=0, z=10.51, rx=0, ry=0, rz=0),
    )


def box_base(
    name, w=89.01, d=72.01, h=21.01, pitch=19.39, wall=2, floor=2.5, rim_drop=4, hinge_d=2.2
):
    top = h / 2 - rim_drop
    rear = floor * 2
    tray = s3d.at(
        s3d.extrude(name, s3d.rect(w, d, r=wall), h - rim_drop, both=True), z=-rim_drop / 2
    )
    tray = hollow_tray(
        tray, w - 2 * wall, d - wall - rear, h - floor, wall, (rear - wall) / 2, -h / 2 + floor
    )
    tray = add_hinges(tray, w, d, top, pitch, rear, rim_drop, hinge_d)
    return tray


def hollow_tray(ob, width, depth, height, radius, inset, bottom):
    tool = s3d.extrude("inside", s3d.rect(width, depth, r=radius), height)
    tool = s3d.fillet(tool, radius / 2, edges="bottom")
    tool = s3d.at(tool, y=-inset, z=bottom)
    return s3d.cut(ob, tool)


def add_hinges(ob, width, depth, top, pitch, rear, rise, bore):
    length = pitch / 2
    barrel = s3d.extrude("hinge", s3d.rect(length, rear), rise)
    barrel = s3d.at(barrel, y=depth / 2 - rear / 2, z=top)
    barrels = s3d.at(barrel, on=s3d.grid(5, 1, pitch))
    s3d.join(ob, barrels)
    frame = s3d.Frame((width / 2, depth / 2 - rear / 2, top + rise - bore), normal=(1, 0, 0))
    return s3d.hole(ob, bore, on=frame, depth=width)
