import math

import sand3d as s3d


def curved_lever_alone():
    b0 = curved_lever_body()
    return s3d.assembly("curved_lever_alone", b0)


def curved_lever_body():
    return s3d.group(
        "curved_lever_body",
        s3d.transform(curved_lever("curved_lever"), x=0, y=0, z=36.5, rx=0, ry=0, rz=0),
    )


def curved_lever(
    name,
    length=304.8,
    width=38.1,
    height=73,
    thickness=25.4,
    hole_d=7.62,
    outer_d=217.63,
    inner_d=208.96,
    root_d=10.16,
    outer_x=50.8,
    outer_z=72.31,
    inner_x=68.41,
    inner_z=95.49,
    root_x=42.03,
    root_z=-0.35,
    lean=20,
):
    bottom = -height / 2
    top = height / 2
    root_r = root_d / 2
    outer_r = outer_d / 2
    inner_r = inner_d / 2
    tip_z = outer_z - math.sqrt(outer_r**2 - (length / 2 - outer_x) ** 2)
    tip_angle = math.degrees(math.atan2(tip_z - outer_z, length / 2 - outer_x))
    inner_tip = math.degrees(math.atan2(tip_z - inner_z, length / 2 - inner_x))
    tangent_angle = math.degrees(math.atan2(root_z - inner_z, root_x - inner_x))
    root_start = 180 + lean
    root_start_x = root_x - root_r * math.cos(math.radians(lean))
    root_start_z = root_z - root_r * math.sin(math.radians(lean))
    cap_inner_z = top - thickness / 2 * math.sin(math.radians(lean))
    cap_inner_x = root_start_x + (cap_inner_z - root_start_z) * math.tan(math.radians(lean))
    cap_outer_x = cap_inner_x - thickness / 2 * math.cos(math.radians(lean))
    foot_x = cap_outer_x - (top - bottom - thickness) * math.tan(math.radians(lean))
    outline = s3d.poly(
        [
            (-length / 2, bottom + thickness),
            (-length / 2, bottom),
            (outer_x, outer_z - outer_r),
            s3d.arc(center=(outer_x, outer_z), r=outer_r, start=-90, end=tip_angle),
            s3d.arc(center=(inner_x, inner_z), r=inner_r, start=inner_tip, end=tangent_angle),
            s3d.arc(center=(root_x, root_z), r=root_r, start=tangent_angle, end=root_start - 360),
            (cap_inner_x, cap_inner_z),
            (cap_outer_x, top),
            (foot_x, bottom + thickness),
        ]
    )
    lever = s3d.extrude(name, outline, width, both=True)
    pivot_bore(lever, hole_d, -length / 2 + hole_d * 4 / 3, bottom + thickness / 2)
    return s3d.at(lever, rx=90)


def pivot_bore(lever, diameter, x, z):
    return s3d.hole(lever, diameter, on=(x, z))
