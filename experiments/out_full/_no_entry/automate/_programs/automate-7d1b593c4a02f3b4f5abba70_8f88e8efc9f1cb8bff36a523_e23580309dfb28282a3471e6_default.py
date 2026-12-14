import math
import sand3d as s3d


def articulated_tube():
    root_segment = root_segment_body()
    middle_segment = tube_segment(root_segment, "middle_segment", x=-12.09, y=-67.45, z=196.52, ry=90)
    side_segment = tube_segment(root_segment, "side_segment", x=50.79, y=19.67, z=196.52, rx=90)
    end_segment = tube_segment(
        middle_segment,
        "end_segment",
        x=87.12,
        z=-62.88,
        ry=90,
        rz=-180,
        piece_rx=180,
        piece_ry=0,
        piece_x=16.75,
        piece_z=-54.7,
    )
    return s3d.assembly("articulated_tube", root_segment, middle_segment, side_segment, end_segment)


def tube_segment(
    parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=32.42, piece_z=-46.13, piece_rx=0, piece_ry=-90
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    segment = s3d.at(segment_body(name, x=piece_x, z=piece_z, rx=piece_rx, ry=piece_ry), on=frame)
    s3d.joint(f"{name}_spin", segment, frame, kind="continuous")
    return segment


def root_segment_body():
    curved_tube_1 = curved_tube("curved_tube_1")
    curved_tube_1 = s3d.transform(curved_tube_1, x=34.05, y=-35.03, z=196.52, rx=-90, ry=0, rz=180)
    return s3d.group("root_segment", curved_tube_1)


def segment_body(name, x=32.42, z=-46.13, rx=0, ry=-90):
    piece = curved_tube(f"{name}_piece")
    piece = s3d.transform(piece, x=x, z=z, rx=rx, ry=ry, rz=0)
    return s3d.group(name, piece)


def curved_tube(name, width=92.27, depth=89.15, height=109.41, bend_run=63.53, correction=1.2):
    diameter = depth / 2
    rise = height - diameter / 2
    end_x = width / 2
    start_x = end_x - bend_run
    bottom = -height / 2
    diagonal = math.sqrt(3) / 2
    path = elbow_path(start_x, bottom, bend_run, rise, diagonal, correction)
    return s3d.sweep(name, s3d.circle(diameter), path)


def elbow_path(start_x, bottom, run, rise, diagonal, correction):
    return s3d.spline(
        [
            (start_x, 0, bottom),
            (start_x + run * (1 - diagonal) - correction, 0, bottom + rise / 2),
            (start_x + run / 2, 0, bottom + rise * diagonal - correction),
            (start_x + run, 0, bottom + rise),
        ],
        tangents=((0, 0, 1), (1, 0, 0)),
    )
