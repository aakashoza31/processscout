import sand3d as s3d


def folding_panel():
    fixed_support = fixed_support_body()
    rotating_panel = hinge(fixed_support, "rotating_panel", x=-22.88, y=-6.18, z=13.1, rx=60.81)
    return s3d.assembly("folding_panel", fixed_support, rotating_panel)


def hinge(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_panel = s3d.at(rotating_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_panel, frame, kind="continuous")
    return rotating_panel


def fixed_support_body():
    square_panel_1 = s3d.transform(
        block("fixed_support_square_panel_1", 25.4, 5.08, 25.4), x=-20.34, y=0.01, z=24.19, ry=29.19, rz=90
    )
    square_panel_2 = s3d.transform(
        block("fixed_support_square_panel_2", 25.4, 5.08, 25.4), x=15.22, y=0.01, z=24.19, ry=29.19, rz=90
    )
    narrow_panel = s3d.transform(
        block("fixed_support_narrow_panel", 10.16, 5.08, 35.56), x=17.76, y=-7.42, z=10.88, rx=60.81
    )
    square_panel_3 = s3d.transform(
        block("fixed_support_square_panel_3", 25.4, 5.08, 25.4), x=10.14, y=0.01, z=24.19, ry=29.19, rz=90
    )
    long_panel_1 = s3d.transform(
        block("fixed_support_long_panel_1", 45.72, 5.08, 30.48), x=-0.02, y=-12.05, z=33.84, rx=-29.19
    )
    long_panel_2 = s3d.transform(
        block("fixed_support_long_panel_2", 45.72, 5.08, 30.48), x=-0.02, y=14.56, z=18.97, rx=-29.19
    )
    short_panel = s3d.transform(
        block("fixed_support_short_panel", 45.72, 5.08, 25.4), x=-0.02, y=7.45, z=37.49, rx=60.81
    )
    square_panel_4 = s3d.transform(
        block("fixed_support_square_panel_4", 25.4, 5.08, 25.4), x=20.3, y=0.01, z=24.19, ry=29.19, rz=90
    )
    return s3d.group(
        "fixed_support",
        square_panel_1,
        square_panel_2,
        narrow_panel,
        square_panel_3,
        long_panel_1,
        long_panel_2,
        short_panel,
        square_panel_4,
    )


def rotating_panel_body(name):
    piece = s3d.transform(block(f"{name}_piece", 35.56, 5.08, 35.56), x=17.78, y=-2.54, z=0)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
