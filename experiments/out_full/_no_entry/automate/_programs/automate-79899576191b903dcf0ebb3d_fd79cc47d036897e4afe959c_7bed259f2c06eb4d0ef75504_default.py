import sand3d as s3d
import math


def coil_spring():
    root_segment = root_segment_body()
    upper_segment = segment(root_segment, "upper_segment", x=21.46, y=35.97, z=146.68, rx=68.74, ry=69.08, rz=-124.58)
    lower_segment = segment(
        root_segment,
        "lower_segment",
        x=0.5,
        y=15.11,
        z=76.53,
        rx=105.18,
        ry=40.07,
        rz=83.8,
        piece_ry=90,
        piece_rz=-90,
        piece_x=0,
        piece_y=-38.27,
        piece_z=-24.26,
    )
    end_segment = segment(
        upper_segment,
        "end_segment",
        x=-1.65,
        y=76.1,
        rx=-175.62,
        rz=-178.76,
        piece_rz=166.06,
        piece_x=37.14,
        piece_y=-9.22,
    )
    return s3d.assembly("coil_spring", root_segment, upper_segment, lower_segment, end_segment)


def segment(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=-0.83,
    piece_y=38.26,
    piece_z=24.26,
    piece_ry=-90,
    piece_rz=-88.76,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(segment_body(name, x=piece_x, y=piece_y, z=piece_z, ry=piece_ry, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def root_segment_body():
    piece = coil_segment("coil_segment_1")
    piece = s3d.transform(piece, x=33.87, y=19, z=106.93, rx=-19.85, ry=11.56, rz=-16.11)
    return s3d.group("root_segment", piece)


def segment_body(name, x=-0.83, y=38.26, z=24.26, ry=-90, rz=-88.76):
    piece = coil_segment(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=z, ry=ry, rz=rz)
    return s3d.group(name, piece)


def coil_segment(name, width=49.98, depth=37.97, height=97.28):
    tube_d = depth / 2
    radius = (height - tube_d) / 2
    path = s3d.arc(center=(0, 0), r=radius, start=90, end=270)
    rod = s3d.sweep(name, s3d.circle(tube_d), path)
    return s3d.at(rod, rx=90, rz=180, x=-width / 2)
