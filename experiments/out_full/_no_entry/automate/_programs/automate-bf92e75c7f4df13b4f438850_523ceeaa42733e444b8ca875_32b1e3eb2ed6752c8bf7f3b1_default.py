import sand3d as s3d


def panel_rack():
    part_a = part_a_body()
    pivoting_panel = spinning_panel(part_a, "pivoting_panel", x=77.8, y=42.18, z=179.53, rx=90)
    return s3d.assembly("panel_rack", part_a, pivoting_panel)


def spinning_panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_panel = s3d.at(pivoting_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_panel, frame, kind="continuous")
    return pivoting_panel


def part_a_body():
    panel_1 = s3d.transform(panel("panel_1"), x=21.19, y=-43.65, z=109.4)
    panel_2 = s3d.transform(panel("panel_2"), x=103.32, y=29.48, z=146.76, ry=-37.91)
    panel_3 = s3d.transform(panel("panel_3"), x=46.59, y=-43.65, z=217.86)
    panel_4 = s3d.transform(panel("panel_4"), x=122.79, y=-43.65, z=217.86)
    panel_5 = s3d.transform(panel("panel_5"), x=41.45, y=-7.02, z=124.32)
    panel_6 = s3d.transform(panel("panel_6"), x=-93.31, y=-18.24, z=246.67)
    panel_7 = s3d.transform(panel("panel_7"), x=21.19, y=-43.65, z=217.86)
    panel_8 = s3d.transform(panel("panel_8"), x=97.39, y=-43.65, z=217.86)
    panel_9 = s3d.transform(panel("panel_9"), x=71.99, y=-43.65, z=217.86)
    panel_10 = s3d.transform(panel("panel_10"), x=168.31, y=89.39, z=41.53)
    panel_11 = s3d.transform(panel("panel_11"), x=93.33, y=93.54, z=252.72)
    panel_13 = s3d.transform(panel("panel_13"), x=-168.32, y=-93.49, z=198.76)
    return s3d.group(
        "part_a_body",
        panel_1,
        panel_2,
        panel_3,
        panel_4,
        panel_5,
        panel_6,
        panel_7,
        panel_8,
        panel_9,
        panel_10,
        panel_11,
        panel_13,
    )


def pivoting_panel_body(name):
    piece = s3d.transform(panel(f"{name}_piece"), y=-41.53, z=-12.7, rx=90)
    return s3d.group(name, piece)


def panel(name):
    return s3d.extrude(name, s3d.rect(104.04, 25.4), 83.06, both=True)
