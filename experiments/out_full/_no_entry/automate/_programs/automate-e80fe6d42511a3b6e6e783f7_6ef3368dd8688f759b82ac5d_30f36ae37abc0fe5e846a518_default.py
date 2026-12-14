import math
import sand3d as s3d


def shaft_support_assembly():
    drive_shaft = drive_shaft_body()
    left_support = bearing_support(drive_shaft, "left_support", x=-51.63, y=-0.98, z=53.09, rx=90, ry=-85.91)
    idler_shaft = spinning_shaft(left_support, "idler_shaft", y=-15.18, z=-38.1, rx=-90, ry=62.73)
    right_support = bearing_support(
        idler_shaft,
        "right_support",
        z=-76.2,
        rx=180,
        rz=-96.56,
        piece_rx=0,
        piece_ry=90,
        piece_rz=-90,
        piece_x=-1.66,
        piece_y=-3.25,
        piece_z=19.05,
    )
    return s3d.assembly("shaft_support_assembly", drive_shaft, left_support, idler_shaft, right_support)


def bearing_support(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=0,
    piece_y=6.35,
    piece_z=-38.1,
    piece_rx=-90,
    piece_ry=0,
    piece_rz=0,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support = s3d.at(
        support_body(name, x=piece_x, y=piece_y, z=piece_z, rx=piece_rx, ry=piece_ry, rz=piece_rz), on=frame
    )
    s3d.joint(f"{name}_spin", support, frame, kind="continuous")
    return support


def spinning_shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_body = s3d.at(idler_shaft_body(name), on=frame)
    s3d.joint(f"{name}_spin", shaft_body, frame, kind="continuous")
    return shaft_body


def drive_shaft_body():
    piece = s3d.transform(shaft("shaft_2"), x=-51.63, y=-42.25, z=53.09)
    return s3d.group("drive_shaft", piece)


def support_body(name, x=0, y=6.35, z=-38.1, rx=-90, ry=0, rz=0):
    piece = s3d.transform(bearing_block(f"{name}_piece"), x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def idler_shaft_body(name):
    piece = s3d.transform(shaft(f"{name}_piece"), z=-38.1, rx=90)
    return s3d.group(name, piece)


def bearing_block(name, width=38.1, length=76.2, height=43.08):
    roof_stations = [
        (-38.1, 9.36),
        (-31.73, 12.54),
        (-27.99, 12.54),
        (-24.25, 11.42),
        (-20.5, 9.36),
        (-16.76, 7.3),
        (-13.76, 6.92),
        (-10.2, 9.17),
        (-6.46, 13.29),
        (-2.52, 17.41),
        (1.22, 19.47),
        (4.96, 20.6),
        (12.45, 20.41),
        (19.94, 18.73),
        (27.43, 16.48),
        (34.92, 13.67),
        (38.1, 12.54),
    ]
    roof = [(y * length / 76.2, z * height / 43.08) for y, z in reversed(roof_stations)]
    profile = s3d.poly([(-length / 2, -height / 2), (length / 2, -height / 2), roof[0], s3d.spline(roof)])
    return s3d.transform(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(38.1), 76.2, both=True), rx=90)
