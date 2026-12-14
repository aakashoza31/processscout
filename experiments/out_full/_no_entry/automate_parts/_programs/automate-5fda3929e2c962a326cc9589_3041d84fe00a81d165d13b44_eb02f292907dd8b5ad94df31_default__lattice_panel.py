import math

import sand3d as s3d


def lattice_panel_alone():
    b0 = lattice_panel_body()
    return s3d.assembly("lattice_panel_alone", b0)


def lattice_panel_body():
    return s3d.group(
        "lattice_panel_body",
        s3d.transform(lattice_panel("lattice_panel"), x=0, y=0, z=53.65, rx=0, ry=0, rz=0),
    )


def lattice_panel(
    name,
    width=107.3,
    length=153,
    height=107.3,
    wall=3,
    radius=5,
    pitch=40,
    hole_width=30,
    hole_length=60,
    flat=8,
    rib=1.3,
):
    inset = rib / 2
    outer = s3d.extrude(name, s3d.rect(width - rib, height - rib, r=radius), length, both=True)
    outer = s3d.at(outer, rx=90, x=-inset, z=-inset)
    core = s3d.extrude(
        "inside",
        s3d.rect(width - rib - 2 * wall, height - rib - 2 * wall, r=radius),
        length - wall,
        both=True,
    )
    core = s3d.at(core, rx=90, x=-inset, y=-wall / 2, z=-inset)
    panel = s3d.cut(outer, core)
    panel = side_windows(panel, width, pitch, hole_width, hole_length, flat)
    panel = top_windows(panel, height, pitch, hole_width, hole_length, flat)
    return panel


def hex_profile(w, l, flat):
    return s3d.poly(
        [
            (0, l / 2),
            (w / 2, flat / 2),
            (w / 2, -flat / 2),
            (0, -l / 2),
            (-w / 2, -flat / 2),
            (-w / 2, flat / 2),
        ]
    )


def side_windows(panel, width, pitch, w, l, flat):
    tool = s3d.extrude("side_windows", hex_profile(w, l, flat), width + 2, both=True)
    tool = s3d.at(tool, rx=90, rz=90, on=s3d.grid(1, 3, 0, pitch))
    return s3d.cut(panel, tool)


def top_windows(panel, height, pitch, w, l, flat):
    tool = s3d.extrude("top_windows", hex_profile(w, l, flat), height + 2, both=True)
    tools = s3d.at(tool, on=s3d.grid(2, 2, pitch, pitch * 1.5))
    panel = s3d.cut(panel, tools)
    center = s3d.extrude("middle_window", hex_profile(w, l, flat), height + 2, both=True)
    return s3d.cut(panel, center)
