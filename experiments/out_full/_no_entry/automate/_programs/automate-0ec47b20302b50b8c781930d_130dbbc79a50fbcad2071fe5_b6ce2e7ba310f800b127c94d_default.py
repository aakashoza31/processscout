import sand3d as s3d


def wall_shelf():
    part_a = part_a_body()
    pivoting_rod = pivot_axle(part_a, "pivoting_rod", x=586.51, y=-169.26, z=247.66, rx=-90)
    return s3d.assembly("wall_shelf", part_a, pivoting_rod)


def pivot_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_rod = s3d.at(pivoting_rod_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivoting_rod, frame, kind="continuous")
    return pivoting_rod


def part_a_body():
    pieces = []
    pieces.append(s3d.transform(back_panel("back_panel_piece"), x=19.01, y=-171.92, z=209.56, rx=0, ry=-90, rz=180))
    pieces.append(
        s3d.transform(block("side_panel_piece", 139.7, 19.05, 381), x=-288.14, y=165.13, z=209.56, rx=0, ry=0, rz=0)
    )
    pieces.append(
        s3d.transform(block("support_rail_piece", 38.1, 19.05, 817.5), x=50.76, y=-159.73, z=381.01, rx=0, ry=90, rz=0)
    )
    pieces.append(
        s3d.transform(
            block("support_rail_long_piece", 38.1, 19.05, 995.3), x=139.66, y=-159.73, z=38.11, rx=0, ry=90, rz=0
        )
    )
    pieces.append(s3d.transform(block("mounting_bracket_1", 44.45, 241.3, 19.05), x=-620.75, y=3.72, z=28.58))
    pieces.append(
        s3d.transform(block("shelf_panel_piece", 381, 5.59, 293.62), x=-595.73, y=-22.45, z=209.56, rx=0, ry=90, rz=90)
    )
    pieces.append(s3d.transform(block("end_cap_piece", 120.65, 88.9, 17.16), x=576.99, y=134.33, z=234.96, rx=90))
    pieces.append(s3d.transform(block("divider_panel_piece", 343.66, 5.59, 400.05), x=-360.78, y=2.57, z=200.03, rz=90))
    pieces.append(
        s3d.transform(block("support_bar_1", 44.45, 229.36, 19.05), x=-478.26, y=-159.73, z=377.83, rx=0, ry=90, rz=90)
    )
    pieces.append(
        s3d.transform(block("side_panel_tall_piece", 120.65, 19.05, 312.17), x=576.99, y=-13.17, z=288.93, rx=90)
    )
    pieces.append(s3d.transform(brace_bar("brace_bar_piece"), x=-385.8, y=139.48, z=209.56, rx=-90))
    pieces.append(s3d.transform(block("end_shelf_piece", 120.65, 222.25, 19.05), x=576.99, y=-159.73, z=168.28, rx=90))
    pieces.append(
        s3d.transform(block("support_bar_2", 44.45, 229.36, 19.05), x=-478.26, y=-159.73, z=41.28, rx=0, ry=90, rz=90)
    )
    pieces.append(s3d.transform(block("base_panel_piece", 139.7, 349.25, 19.05), x=-288.14, y=0.03, z=9.53))
    pieces.append(s3d.transform(block("mounting_bracket_2", 44.45, 241.3, 19.05), x=-620.75, y=3.72, z=390.53))
    pieces.append(s3d.transform(block("divider_panel_wide_piece", 279.4, 5.59, 381), x=-503.27, y=127.16, z=209.56))
    pieces.append(s3d.transform(block("front_lip_piece", 317.5, 5.59, 107.95), x=640.11, y=-15.84, z=244.48, rz=90))
    return s3d.group("part_a_body", *pieces)


def pivoting_rod_body(name):
    piece = s3d.transform(pivot_rod(f"{name}_piece"), x=0, y=0, z=147.57, rx=90)
    return s3d.group(name, piece)


def back_panel(name, w=381, t=5.33, h=1236.6):
    shoulder = h * 0.8
    narrow = w * 0.8
    edge = narrow - w / 2
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, shoulder - h / 2),
            (edge, shoulder - h / 2),
            (edge, h / 2),
            (-w / 2, h / 2),
        ]
    )
    panel = s3d.at(s3d.extrude(name, profile, t, both=True), rx=90)
    hole_d = 5
    face = panel.face("+Y")
    s3d.hole(panel, hole_d, on=face.move(x=-edge / 2, y=h * 0.45), depth=t * 2)
    return panel


def pivot_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(31.75), 295.15, both=True), rx=90)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def brace_bar(name, width=44.45, length=381, height=19.05):
    half_w = width / 2
    half_h = height / 2
    section = s3d.poly(
        [(-half_w, -half_h), (half_w, -half_h), (half_w, half_h), (-half_w + half_h, half_h), (-half_w, 0)]
    )
    bar = s3d.extrude(name, section, length, both=True)
    return s3d.at(bar, z=0, rx=90)
