import math
import sand3d as s3d


def comb_assembly():
    main_comb = main_comb_body()
    comb_b_body = spinning_body(main_comb, "comb_b_body", x=-49.88, y=2.44, z=61.9, rx=-90, ry=6.85)
    return s3d.assembly("comb_assembly", main_comb, comb_b_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    comb_b_body = s3d.at(
        comb_b_body_function(
            f"{name}", piece_x=50.73, piece_y=4.33, piece_z=-5.59, piece_rx=90, piece_ry=0, piece_rz=91.01
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", comb_b_body, frame, kind="continuous")
    return comb_b_body


def main_comb_body():
    comb_1 = comb("comb_1")
    comb_1 = s3d.transform(comb_1, x=-45.71, y=3.2, z=67.79, ry=6.85)
    return s3d.group("main_comb", comb_1)


def comb_b_body_function(name, piece_x=50.73, piece_y=4.33, piece_z=-5.59, piece_rx=90, piece_ry=0, piece_rz=91.01):
    piece = comb(f"{name}_piece")
    piece = s3d.transform(piece, x=piece_x, y=piece_y, z=piece_z, rx=piece_rx, ry=piece_ry, rz=piece_rz)
    return s3d.group(name, piece)


def comb(name, pitch=12.7, tooth_d=6.35, tooth_l=11.18, depth=12.7, end_r=9.525, edge_r=0.76):
    count = 11
    cx = -3.44
    half_span = (count - 1) * pitch / 2
    end_c = half_span - pitch / 2
    profile = s3d.poly(
        [
            (cx, -end_c - end_r),
            s3d.arc(center=(cx, -end_c), r=end_r, start=270, end=360),
            (cx + end_r, end_c),
            s3d.arc(center=(cx, end_c), r=end_r, start=0, end=90),
        ]
    )
    spine = s3d.extrude(name, profile, depth / 2)
    spine = s3d.at(spine, rx=90)
    spine = gap_pattern(spine, tooth_d, pitch, count - 1, cx, depth)
    pins = s3d.extrude("tooth", s3d.circle(tooth_d), tooth_l)
    pins = s3d.fillet(pins, edge_r, edges="top")
    pins = s3d.at(pins, on=s3d.grid(1, count, 0, pitch), x=cx)
    pins = s3d.transform(pins, rx=90, y=depth / 2)
    return s3d.join(spine, pins)


def gap_pattern(ob, diameter, pitch, count, x, depth):
    frames = s3d.grid(1, count, 0, pitch, on=s3d.Frame((x, depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))
    return s3d.hole(ob, diameter, on=frames)
