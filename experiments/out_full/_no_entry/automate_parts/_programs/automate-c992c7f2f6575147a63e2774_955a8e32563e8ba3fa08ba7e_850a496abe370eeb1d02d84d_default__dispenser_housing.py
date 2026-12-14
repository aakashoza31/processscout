import math

import sand3d as s3d


def dispenser_housing_alone():
    b0 = dispenser_housing_body()
    return s3d.assembly("dispenser_housing_alone", b0)


def dispenser_housing_body():
    return s3d.group(
        "dispenser_housing_body",
        s3d.transform(dispenser_housing("dispenser_housing"), x=0, y=0, z=21.5, rx=0, ry=0, rz=0),
    )


def dispenser_housing(
    name,
    length=105,
    depth=26.27,
    height=43,
    bore_d=16.4,
    pitch=21.4,
    outer_d=19.4,
    floor=3,
    wall_depth=11.7,
    window_w=6.3,
    window_h=14,
    slot_w=2.8,
    slot_h=18,
    tab_w=4,
    window_top=12.5,
    rear_center=6,
    pin_d=1.5,
    pin_pitch=7,
):
    cy = -depth / 2 + outer_d / 2
    front = cy + wall_depth
    body = s3d.at(
        s3d.extrude(name, s3d.rect(length, wall_depth), height, both=True), y=cy + wall_depth / 2
    )
    lobes = s3d.at(
        s3d.extrude("cups", s3d.circle(outer_d), height, both=True), on=s3d.grid(5, 1, pitch), y=cy
    )
    body = s3d.join(body, lobes)
    body = s3d.hole(
        body,
        bore_d,
        depth=height - floor,
        on=s3d.grid(5, 1, pitch, on=s3d.Frame((0, cy, height / 2))),
    )
    body = wall_windows(
        body, pitch, cy, front, window_w, window_h, slot_w, slot_h, window_top, rear_center, outer_d
    )
    tab_depth = depth / 2 - front
    tab = s3d.extrude("tab", s3d.rect(tab_w, tab_depth), window_h, both=True)
    tab = s3d.at(
        tab, x=(window_w + tab_w) / 2, y=front + tab_depth / 2, z=window_top - window_h / 2
    )
    tab = tab_holes(tab, tab_w, pin_d, pin_pitch)
    tabs = s3d.at(tab, on=s3d.grid(5, 1, pitch))
    return s3d.join(body, tabs)


def wall_windows(
    body, pitch, cy, front, window_w, window_h, slot_w, slot_h, window_top, rear_center, outer_d
):
    window = s3d.extrude("front_windows", s3d.rect(window_w, outer_d), window_h, both=True)
    window = s3d.at(window, on=s3d.grid(5, 1, pitch), y=front, z=window_top - window_h / 2)
    body = s3d.cut(body, window)
    rear = s3d.extrude("rear_slots", s3d.slot(slot_h, slot_w), outer_d)
    rear = s3d.at(rear, rx=90, ry=90, on=s3d.grid(5, 1, pitch), y=cy, z=rear_center)
    return s3d.cut(body, rear)


def tab_holes(tab, tab_w, pin_d, pin_pitch):
    face = s3d.bbox(tab, "+X")
    return s3d.hole(tab, pin_d, on=s3d.grid(1, 2, 0, pin_pitch, on=face))
