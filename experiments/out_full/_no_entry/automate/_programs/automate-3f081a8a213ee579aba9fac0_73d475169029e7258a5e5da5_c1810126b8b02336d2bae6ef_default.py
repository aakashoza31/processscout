import math
import sand3d as s3d


def rotary_shaft_support():
    fixed_housing = fixed_housing_body()
    rotating_shaft = shaft(fixed_housing, "rotating_shaft", x=-8.09, y=29.2, z=12.67, rx=-90, ry=68.07)
    return s3d.assembly("rotary_shaft_support", fixed_housing, rotating_shaft)


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shaft = s3d.at(rotating_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_shaft, frame, kind="continuous")
    return rotating_shaft


def fixed_housing_body():
    bearing_block_piece = bearing_block("fixed_housing_piece")
    bearing_block_piece = s3d.transform(bearing_block_piece, x=-0.04, y=15.87, z=16.22)
    return s3d.group("fixed_housing", bearing_block_piece)


def rotating_shaft_body(name):
    drive_shaft_piece = drive_shaft(f"{name}_piece")
    drive_shaft_piece = s3d.transform(drive_shaft_piece, x=0, y=0, z=-31.75, rx=90, ry=0, rz=0)
    return s3d.group(name, drive_shaft_piece)


def bearing_block(
    name,
    w=36.41,
    d=36.83,
    h=32.51,
    radius=7.62,
    small_d=7.62,
    large_d=13.97,
    small_x=10.59,
    small_z=8.64,
    large_x=-8.05,
    large_z=-3.56,
    back_wall=5.08,
    bevel=1.59,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2 - radius, -h / 2),
            s3d.arc(center=(w / 2 - radius, -h / 2 + radius), r=radius, start=270, end=360),
            (w / 2, h / 2 - radius),
            s3d.arc(center=(w / 2 - radius, h / 2 - radius), r=radius, start=0, end=90),
            (-w / 2 + radius, h / 2),
            s3d.arc(center=(-w / 2 + radius, h / 2 - radius), r=radius, start=90, end=180),
        ]
    )
    block = s3d.extrude(name, outline, d, both=True)
    drill_bores(block, small_d, large_d, small_x, small_z, large_x, large_z, d - back_wall, bevel)
    return s3d.at(block, rx=90)


def drill_bores(block, small_d, large_d, small_x, small_z, large_x, large_z, depth, bevel):
    s3d.hole(
        block,
        small_d,
        on=block.face("top").move(x=small_x, y=small_z),
        csk=(small_d + 2 * bevel, 90),
    )
    s3d.hole(
        block,
        small_d,
        on=block.face("bottom").move(x=small_x, y=-small_z),
        depth=bevel,
        csk=(small_d + 2 * bevel, 90),
    )
    s3d.hole(
        block,
        large_d,
        on=block.face("top").move(x=large_x, y=large_z),
        depth=depth,
        csk=(large_d + 2 * bevel, 90),
    )


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(13.97), 63.5, both=True), rx=90)
