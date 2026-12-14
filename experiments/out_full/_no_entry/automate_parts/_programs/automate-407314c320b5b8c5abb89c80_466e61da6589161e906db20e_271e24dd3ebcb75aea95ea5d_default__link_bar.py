import math

import sand3d as s3d


def link_bar_alone():
    b0 = link_bar_body()
    return s3d.assembly("link_bar_alone", b0)


def link_bar_body():
    return s3d.group(
        "link_bar_body",
        s3d.transform(link_bar("link_bar"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def link_bar(
    name,
    length=25.5,
    width=7.5,
    thickness=5,
    hole_d=2,
    counter_d=6.5,
    recess_r=1.625,
    front=0.25,
    slot_h=0.8,
    counter_depth=3,
):
    pitch = length - width
    radius = width / 2
    cy = front + recess_r
    cx = pitch / 2 - math.sqrt((radius + recess_r) ** 2 - cy**2)
    theta = math.degrees(math.atan2(cy, cx - pitch / 2))
    outline = s3d.poly(
        [
            (-pitch / 2, -radius),
            (pitch / 2, -radius),
            s3d.arc(center=(pitch / 2, 0), r=radius, start=-90, end=theta),
            s3d.arc(center=(cx, cy), r=recess_r, start=theta - 180, end=-90),
            (-cx, front),
            s3d.arc(center=(-cx, cy), r=recess_r, start=-90, end=-theta),
            s3d.arc(center=(-pitch / 2, 0), r=radius, start=180 - theta, end=270),
        ]
    )
    bar = s3d.extrude(name, outline, thickness, both=True)
    axial_holes(bar, pitch, hole_d, counter_d, thickness, counter_depth)
    transverse_slot(bar, counter_d, width, slot_h)
    return bar


def axial_holes(ob, pitch, small_d, large_d, thick, depth):
    s3d.hole(ob, small_d, on=s3d.grid(2, 1, pitch).move(z=thick / 2), depth=thick)
    bottom = s3d.Frame((0, 0, -thick / 2), normal=(0, 0, -1))
    s3d.hole(ob, large_d, on=s3d.grid(2, 1, pitch, on=bottom), depth=depth)


def transverse_slot(ob, width, reach, height):
    tool = s3d.extrude("slot", s3d.rect(width, reach * 2), height, both=True)
    s3d.cut(ob, tool)
