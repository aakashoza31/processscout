import math

import sand3d as s3d


def front_wing_alone():
    b0 = front_wing_body()
    return s3d.assembly("front_wing_alone", b0)


def front_wing_body():
    return s3d.group(
        "front_wing_body",
        s3d.transform(front_wing("front_wing"), x=0, y=0, z=11.13, rx=0, ry=0, rz=0),
    )


def front_wing(
    name,
    w=35.75,
    length=65,
    h=19.26,
    top=8.13,
    root_radius=67.6,
    root_x=-27.88,
    root_z=55.72,
    tip_radius=41.71,
    tip_x=-12.36,
    tip_z=39.79,
    panel_left=-10.42,
    panel_right=11.88,
    root_span=27.71,
    slot_width=6,
    groove_depth=6,
    groove_height=7,
    shoulder_y=16.34,
    shoulder_x=-13.42,
    shoulder_r=3,
    nose_y=5,
    blend=3.85,
    plan_radius=136.175,
    plan_x=-32.19,
    plan_y=121.56,
):
    root = foil(name, -w / 2, w / 2, length, top, root_radius, root_x, root_z)
    boundary = s3d.at(
        s3d.extrude("root_boundary", s3d.circle(plan_radius * 2), h * 4, both=True),
        x=plan_x,
        y=-plan_y,
    )
    boundary = s3d.intersect(boundary, s3d.transform(s3d.copy(boundary), mirror="y"))
    root = s3d.intersect(root, boundary)
    panel = foil("panel", panel_left, panel_right, length, top, tip_radius, tip_x, tip_z)
    wing = s3d.join(root, panel)
    outline = s3d.poly(
        [
            (-w / 2, 0),
            (w / 2, 0),
            (w / 2, nose_y),
            (panel_right, nose_y * 2),
            (panel_right, length / 2),
            (panel_left, length / 2),
            (panel_left, shoulder_y),
            s3d.arc(center=(shoulder_x, shoulder_y), r=shoulder_r, start=0, end=-90),
            (-w / 2, root_span / 2),
        ]
    )
    half = s3d.at(s3d.extrude("plan", outline, h * 2, both=True), z=top - h / 2)
    wing = s3d.intersect(wing, s3d.join(half, s3d.transform(s3d.copy(half), mirror="y")))
    s3d.pocket(wing, s3d.rect(w * 2, slot_width), depth=groove_depth, on=s3d.Frame((0, 0, top)))
    tool = s3d.at(
        s3d.extrude(
            "rear_groove", s3d.rect(groove_depth, root_span - 2 * blend), groove_height, both=True
        ),
        x=-w / 2 + groove_depth / 2,
        z=-groove_height / 2,
    )
    return s3d.cut(wing, tool)


def foil(name, left, right, span, top, radius, cx, cz):
    bottom_left = cz - math.sqrt(radius**2 - (left - cx) ** 2)
    bottom_right = cz - math.sqrt(radius**2 - (right - cx) ** 2)
    a = math.degrees(math.atan2(bottom_left - cz, left - cx))
    b = math.degrees(math.atan2(bottom_right - cz, right - cx))
    profile = s3d.poly(
        [
            (left, top),
            (left, bottom_left),
            s3d.arc(center=(cx, cz), r=radius, start=a, end=b),
            (right, top),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, span, both=True), rx=90)
