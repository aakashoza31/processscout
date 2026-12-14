import math
import sand3d as s3d


def split_washer():
    fixed_segment = fixed_segment_body()
    sliding_segment = segment(fixed_segment, "sliding_segment", x=19.01, y=-1.22, z=18.73, rx=90)
    return s3d.assembly("split_washer", fixed_segment, sliding_segment)


def segment(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_segment = s3d.at(sliding_segment_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_segment, frame, kind="prismatic", range=(-0.3, 0.3))
    return sliding_segment


def fixed_segment_body():
    washer_segment_1 = washer_segment("washer_segment_1")
    washer_segment_1 = s3d.transform(washer_segment_1, x=0.01, y=0.03, z=11.28, rx=180, ry=0, rz=180)
    return s3d.group("fixed_segment", washer_segment_1)


def sliding_segment_body(name):
    piece = washer_segment(f"{name}_piece")
    piece = s3d.transform(piece, x=-19, y=7.75, z=-1.18, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def washer_segment(
    name,
    outer_d=38,
    inner_d=21.4,
    thickness=2.5,
    center_z=-7.75,
    left_tip=0.3,
    left_step=1.9,
    left_top=3.9,
    left_outer_x=17,
    left_inner_x=15,
    right_outer_x=16.8,
    right_inner_x=14.8,
    right_step=1.8,
    right_drop=3.5,
):
    ro = outer_d / 2
    ri = inner_d / 2
    a_outer = 180 - math.degrees(math.asin(left_tip / ro))
    a_inner_left = 180 - math.degrees(math.asin(left_top / ri))
    a_inner_right = -math.degrees(math.asin(right_drop / ri))
    left_x = -math.sqrt(ro * ro - left_tip * left_tip)
    inner_left_x = -math.sqrt(ri * ri - left_top * left_top)
    inner_right_x = math.sqrt(ri * ri - right_drop * right_drop)
    outline = s3d.poly(
        [
            (ro, 0),
            s3d.arc(center=(0, 0), r=ro, start=0, end=a_outer),
            (left_inner_x * -1, left_tip),
            (-left_inner_x, left_step),
            (-left_outer_x, left_step),
            (-left_outer_x, left_top),
            (inner_left_x, left_top),
            s3d.arc(center=(0, 0), r=ri, start=a_inner_left, end=a_inner_right),
            (right_outer_x, -right_drop),
            (right_outer_x, -right_step),
            (right_inner_x, -right_step),
            (right_inner_x, 0),
        ]
    )
    part = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(part, rx=90, z=center_z)
