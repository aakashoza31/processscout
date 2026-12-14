import math

import sand3d as s3d


def rotor_blade_alone():
    b0 = rotor_blade_body()
    return s3d.assembly("rotor_blade_alone", b0)


def rotor_blade_body():
    return s3d.group(
        "rotor_blade_body",
        s3d.transform(rotor_blade("rotor_blade"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def rotor_blade(
    name, width=142.66, span=86.17, thickness=20, tip_d=6, root_height=30, tab_width=3.464
):
    x = width / 2
    y = span / 2
    radius = tip_d / 2
    root = -x + tab_width
    cx = x - radius
    cy = -y + radius
    profile = s3d.poly(
        [
            (root, y),
            (root, y - root_height),
            (cx - radius / 2, cy - radius * math.sqrt(3) / 2),
            s3d.arc(center=(cx, cy), r=radius, start=240, end=420),
        ]
    )
    blade = s3d.extrude(name, profile, thickness, both=True)
    opening = s3d.poly(
        [
            (root + radius, y - radius * math.sqrt(3)),
            (root + radius, y - root_height + radius * (math.sqrt(2) - 1)),
            (cx, cy),
        ]
    )
    s3d.pocket(blade, opening, on=blade.face("top"))
    return root_tab(blade, root, tab_width, y - root_height / 2, root_height, thickness)


def root_tab(blade, root, width, center_y, length, thickness):
    section = s3d.poly(
        [
            (root, -thickness / 8),
            (root - width, -thickness / 4),
            (root - width, thickness / 4),
            (root, thickness / 8),
        ]
    )
    tab = s3d.extrude("root_tab", section, length, both=True)
    tab = s3d.at(tab, rx=90, y=center_y)
    return s3d.join(blade, tab)
