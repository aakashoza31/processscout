import sand3d as s3d


def folding_panel():
    fixed_panel = fixed_panel_body()
    hinged_panel = panel_leaf(fixed_panel, "hinged_panel", x=12, y=-2.13, z=408.47, rx=-45)
    pivoting_rail = rail(fixed_panel, "pivoting_rail", x=-521.4, y=375.04, z=785.64, rx=-90, ry=45, rz=90)
    return s3d.assembly("folding_panel", fixed_panel, hinged_panel, pivoting_rail)


def panel_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel = s3d.at(hinged_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", panel, frame, kind="continuous")
    return panel


def rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    metal_rail = s3d.at(pivoting_rail_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", metal_rail, frame, kind="continuous")
    return metal_rail


def fixed_panel_body():
    panel_2 = s3d.transform(panel("panel_2"), x=-254.7, y=-15.6, z=421.94, rx=-45)
    return s3d.group("fixed_panel", panel_2)


def hinged_panel_body(name):
    hinged_panel_piece = s3d.transform(panel(f"{name}_piece"), x=267.36, y=3.14, z=0, rz=4.76)
    return s3d.group(name, hinged_panel_piece)


def pivoting_rail_body(name):
    pivoting_rail_piece = s3d.transform(metal_rail(f"{name}_piece"), x=-1.59, y=508, z=12.7)
    return s3d.group(name, pivoting_rail_piece)


def panel(name):
    return s3d.extrude(name, s3d.rect(533.4, 38.1), 1066.8, both=True)


def metal_rail(name):
    length = 1066.8
    width = 25.4
    thickness = 3.18
    section = s3d.poly(
        [
            (-width / 2, -width / 2),
            (width / 2, -width / 2),
            (width / 2, -width / 2 + thickness),
            (-width / 2 + thickness, -width / 2 + thickness),
            (-width / 2 + thickness, width / 2),
            (-width / 2, width / 2),
        ]
    )
    rail = s3d.extrude(name, section, length, both=True)
    rail = s3d.transform(rail, rx=90)
    s3d.hole(rail, 5, depth=thickness, on=s3d.grid(1, 46, 0, 22.5).move(x=-width / 2, z=0))
    return rail
