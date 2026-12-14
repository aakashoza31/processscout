import math
import sand3d as s3d


def curved_linkage():
    base_segment = base_segment_body()
    moving_segment = curved_link(base_segment, "moving_segment", x=28.91, y=0.01, z=-0.03, ry=90)
    return s3d.assembly("curved_linkage", base_segment, moving_segment)


def curved_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_segment = s3d.at(moving_segment_body(f"{name}_moving_segment"), on=frame)
    s3d.joint(f"{name}_slide", moving_segment, frame, kind="prismatic", range=(-6.6, 6.6))
    s3d.joint(f"{name}_spin", moving_segment, frame, kind="continuous")
    return moving_segment


def base_segment_body():
    piece = curved_segment("curved_segment_1")
    piece = s3d.transform(piece, x=0.05, y=6.01, z=8)
    return s3d.group("base_segment", piece)


def moving_segment_body(name):
    piece = curved_segment(f"{name}_piece")
    piece = s3d.transform(piece, x=-8.03, y=-6, z=-28.86, ry=-90)
    return s3d.group(name, piece)


def curved_segment(
    name,
    bore_d=108.04,
    shaft_d=118.42,
    length=12,
    width=65.76,
    height=16.06,
    axis_x=-7.67,
    axis_z=-51.18,
    end_angle=40,
):
    ri, ro = bore_d / 2, shaft_d / 2
    left_x = -width / 2 - axis_x
    left_z = math.sqrt(ro * ro - left_x * left_x)
    slope = -math.tan(math.radians(end_angle))
    intercept = left_z - slope * left_x
    a = 1 + slope * slope
    b = 2 * slope * intercept
    c = intercept * intercept - ri * ri
    inner_x = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    inner_z = slope * inner_x + intercept
    bottom = -height / 2 - axis_z
    outer_start = math.degrees(math.asin(bottom / ro))
    outer_end = math.degrees(math.atan2(left_z, left_x))
    inner_start = math.degrees(math.atan2(inner_z, inner_x))
    inner_end = math.degrees(math.asin(bottom / ri))
    outline = s3d.poly(
        [
            s3d.arc((0, 0), ro, start=outer_start, end=outer_end),
            (inner_x, inner_z),
            s3d.arc((0, 0), ri, start=inner_start, end=inner_end),
        ]
    )
    part = s3d.extrude(name, outline, length, both=True)
    return s3d.transform(part, rx=90, x=axis_x, z=axis_z)
