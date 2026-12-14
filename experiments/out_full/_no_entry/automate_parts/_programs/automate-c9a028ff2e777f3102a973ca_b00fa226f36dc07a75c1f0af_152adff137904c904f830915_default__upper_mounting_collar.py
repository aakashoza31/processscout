import math

import sand3d as s3d


def upper_mounting_collar_alone():
    b0 = upper_mounting_collar_body()
    return s3d.assembly("upper_mounting_collar_alone", b0)


def upper_mounting_collar_body():
    return s3d.group(
        "upper_mounting_collar_body",
        s3d.transform(
            upper_mounting_collar("upper_mounting_collar"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def upper_mounting_collar(
    name, w=57.15, d=92.08, t=12.7, bore=40.89, upper_bore=48.51, lower_bore=50.8
):
    cy = (d - w) / 2
    wall = t / 4
    rail_x = t / 2 + wall / 2
    back = -d / 2
    front = cy - w / 2
    part = s3d.at(s3d.extrude(name, s3d.circle(w), t, both=True), y=cy)
    rail_length = front - back + t / 2
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(wall, rail_length), t, both=True),
        x=rail_x,
        y=back + rail_length / 2,
    )
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    end = s3d.at(s3d.extrude("end", s3d.rect(t + 2 * wall, wall), t, both=True), y=back + wall / 2)
    part = s3d.join(part, rail, twin, end)
    collar_bores(part, cy, t, bore, upper_bore, lower_bore)
    transverse_bores(part, t, wall, back)
    return part


def collar_bores(part, cy, t, bore, upper_bore, lower_bore):
    s3d.hole(part, bore, on=s3d.Frame((0, cy, t / 2)))
    s3d.hole(part, upper_bore, on=s3d.Frame((0, cy, t / 2)), depth=t * 3 / 8)
    s3d.hole(part, lower_bore, on=s3d.Frame((0, cy, -t / 2), normal=(0, 0, -1)), depth=t * 3 / 8)


def transverse_bores(part, t, wall, back):
    center_y = back + t + wall
    frames = s3d.grid(2, 1, wall, on=s3d.Frame((t / 2 + wall, center_y, 0), normal=(1, 0, 0)))
    s3d.hole(part, t / 2, on=frames)
