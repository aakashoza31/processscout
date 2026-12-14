import sand3d as s3d


def hinged_machine_housing():
    housing = housing_body()
    panel = door_leaf(housing, "panel", x=-679.57, y=-485.02, z=993.85, ry=19)
    return s3d.assembly("hinged_machine_housing", housing, panel)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel = s3d.at(
        panel_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", panel, frame, kind="continuous")
    return panel


def housing_body():
    shaft_piece = s3d.transform(shaft("housing_piece"), x=0.02, y=14.98, z=1933.98)
    tapered_housing_piece = s3d.transform(tapered_housing("housing_piece"), x=0.02, y=14.98, z=993.85)
    return s3d.group("housing", shaft_piece, tapered_housing_piece)


def panel_body(name):
    panel_piece = s3d.transform(swing_panel(f"{name}_piece"), x=450, y=-15, z=0, ry=90, rz=90)
    return s3d.group(name, panel_piece)


def swing_panel(name):
    return s3d.extrude(name, s3d.rect(1482.53, 900.0), 30.0, both=True)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(367.01), 262.0, both=True))


def tapered_housing(name, width=2127.91, depth=1000, height=1618.28, top_width=1000, wall=100):
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (top_width / 2, height / 2),
            (-top_width / 2, height / 2),
        ]
    )
    housing = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    return open_front(housing, wall)


def open_front(housing, wall):
    return s3d.shell(housing, wall, open="-Y")
