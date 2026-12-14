import math

import sand3d as s3d


def pivot_cam_alone():
    b0 = pivot_cam_body()
    return s3d.assembly("pivot_cam_alone", b0)


def pivot_cam_body():
    return s3d.group(
        "pivot_cam_body",
        s3d.transform(pivot_cam("pivot_cam"), x=0, y=0, z=42.32, rx=0, ry=0, rz=0),
    )


def pivot_cam(
    name,
    foot_d=76.2,
    foot_h=31.75,
    lug_t=31.75,
    crown_d=50.8,
    hole_d=12.7,
    blend=5.08,
    bottom=-42.32,
    pivot_z=14.83,
):
    base_top = bottom + foot_h
    foot = s3d.at(s3d.cylinder(name, foot_d, foot_h), z=bottom)
    lug = cam_lug("lug", foot_d, lug_t, crown_d, base_top, pivot_z, blend)
    root = root_blend("root", foot_d, lug_t, base_top, blend)
    foot = s3d.join(foot, lug, root)
    return s3d.hole(foot, hole_d, on=s3d.Frame(origin=(0, 0, pivot_z), normal=(0, 1, 0)))


def cam_lug(name, width, thickness, diameter, bottom, center, blend):
    radius = diameter / 2
    angle = 22.5
    x = radius * math.cos(math.radians(angle))
    z = center + radius * math.sin(math.radians(angle))
    outline = s3d.poly(
        [
            (-width / 2, bottom - blend),
            (width / 2, bottom - blend),
            (width / 2, bottom),
            (x, z),
            s3d.arc(center=(0, center), r=radius, start=angle, end=180 - angle),
            (-width / 2, bottom),
        ]
    )
    lug = s3d.extrude(name, outline, thickness, both=True)
    lug = s3d.fillet(lug, blend, edges="top bottom")
    return s3d.at(lug, rx=90)


def root_blend(name, width, thickness, z, r):
    side = thickness / 2
    profile = s3d.poly(
        [
            (side, z),
            (side + r, z),
            s3d.arc(center=(side + r, z + r), r=r, start=270, end=180),
            (side, z),
        ]
    )
    half = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)
    other = s3d.transform(s3d.copy(half), mirror="y")
    root = s3d.join(half, other)
    limit = s3d.at(s3d.cylinder("limit", width, r * 2), z=z - r / 2)
    return s3d.intersect(root, limit)
