import math

import sand3d as s3d


def wedge_arm_alone():
    b0 = wedge_arm_body()
    return s3d.assembly("wedge_arm_alone", b0)


def wedge_arm_body():
    return s3d.group(
        "wedge_arm_body",
        s3d.transform(wedge_arm("wedge_arm"), x=0, y=0, z=32.25, rx=0, ry=0, rz=0),
    )


def wedge_arm(
    name,
    width=100,
    depth=86.35,
    height=64.5,
    rib_width=10,
    plate_drop=12,
    rib_depth=15,
    end_y=34.85,
):
    slope = 2 / 3
    dy = rib_depth / math.sqrt(1 + slope * slope)
    dz = slope * dy
    low_z = height - slope * (end_y + depth / 2)
    toe_y = -depth / 2 + plate_drop / slope
    plate = section_prism(
        name,
        [(-depth / 2, low_z), (end_y, height), (end_y, height - plate_drop), (toe_y, low_z)],
        width,
    )
    rib = section_prism(
        "rib",
        [
            (toe_y, low_z),
            (end_y, height - plate_drop),
            (end_y + dz, height - plate_drop - dy),
            (toe_y + dz, low_z - dy),
        ],
        rib_width,
    )
    return s3d.transform(s3d.join(plate, rib), z=-height / 2)


def section_prism(name, outline, width):
    profile = s3d.poly([(-z, y) for y, z in outline])
    return s3d.at(s3d.extrude(name, profile, width, both=True), ry=90)
