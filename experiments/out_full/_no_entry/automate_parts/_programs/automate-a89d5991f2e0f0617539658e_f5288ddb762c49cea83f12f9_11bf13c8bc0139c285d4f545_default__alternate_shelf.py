import math

import sand3d as s3d


def alternate_shelf_alone():
    b0 = alternate_shelf_body()
    return s3d.assembly("alternate_shelf_alone", b0)


def alternate_shelf_body():
    return s3d.group(
        "alternate_shelf_body",
        s3d.transform(alternate_shelf("alternate_shelf"), x=0, y=0, z=7.51, rx=0, ry=0, rz=0),
    )


def alternate_shelf(
    name,
    radius=125,
    thickness=15,
    skin=2.5,
    wall=3,
    inner_radius=71.81,
    corner_radius=10,
    center=65.39,
    tab_length=20,
    tab_pitch=60,
):
    outline = s3d.poly(
        [
            (center - radius, center),
            s3d.arc(center=(center, center), r=radius, start=180, end=270),
            (center, center - corner_radius),
            s3d.arc(center=(center, center), r=corner_radius, start=270, end=180),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    depth = thickness - skin
    cavity = sector(
        "underside cavities",
        radius - skin,
        center - wall,
        depth + thickness,
        -thickness * 1.5,
        center,
    )
    ring_outer = s3d.at(
        s3d.cylinder("circular rib", (inner_radius + wall) * 2, thickness * 2),
        x=center,
        y=center,
        z=-thickness,
    )
    ring_inner = s3d.at(
        s3d.cylinder("rib inside", inner_radius * 2, thickness * 2),
        x=center,
        y=center,
        z=-thickness,
    )
    rib = s3d.cut(ring_outer, ring_inner)
    diagonal = s3d.at(
        s3d.extrude("diagonal rib", s3d.rect(radius * 2, wall), thickness * 2, both=True),
        rz=45,
        x=center - radius / 2,
        y=center - radius / 2,
    )
    cavity = s3d.cut(cavity, rib, diagonal)
    plate = s3d.cut(plate, cavity)
    return add_tabs(plate, center, wall, thickness, tab_length, tab_pitch)


def sector(name, radius, end, height, bottom, circle_center):
    disk = s3d.at(
        s3d.cylinder(name, radius * 2, height), x=circle_center, y=circle_center, z=bottom
    )
    block = s3d.at(
        s3d.box("quadrant limit", radius, radius, height),
        x=end - radius / 2,
        y=end - radius / 2,
        z=bottom,
    )
    return s3d.intersect(disk, block)


def add_tabs(plate, center, wall, thickness, length, pitch):
    barrel = s3d.extrude("edge hinges", s3d.circle(wall * 2), length, both=True)
    frames = s3d.grid(
        2, 1, pitch, on=s3d.Frame((center - pitch, center + wall / 2, thickness / 2 - wall))
    )
    copies = s3d.at(barrel, on=frames, ry=90)
    for tab in copies:
        other = s3d.transform(s3d.copy(tab), mirror="x")
        other = s3d.transform(other, rz=-90)
        plate = s3d.join(plate, tab, other)
    return plate
