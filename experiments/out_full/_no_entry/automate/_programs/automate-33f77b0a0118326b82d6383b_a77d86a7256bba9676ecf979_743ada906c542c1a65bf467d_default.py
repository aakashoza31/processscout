import sand3d as s3d


def sliding_panel_latch():
    panel_mount = panel_mount_body()
    upper_carriage = panel_carriage(panel_mount, "upper_carriage", x=-13.61, y=2.02, z=304.76, rx=-90)
    latch_carriage = latch_mechanism(upper_carriage, "latch_carriage", x=-5.46, y=-22.65, z=-15.24, rx=90)
    return s3d.assembly("sliding_panel_latch", panel_mount, upper_carriage, latch_carriage)


def panel_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_carriage = s3d.at(upper_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", upper_carriage, frame, kind="prismatic", range=(-27.4, 23.4))
    return upper_carriage


def latch_mechanism(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    latch_carriage = s3d.at(latch_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", latch_carriage, frame, kind="prismatic", range=(0, 14.6))
    return latch_carriage


def panel_mount_body():
    mounting_panel_piece = s3d.at(mounting_panel("panel_mount_piece"), x=-7.26, y=0.04, z=152.36)
    return s3d.group("panel_mount", mounting_panel_piece)


def upper_carriage_body(name):
    piece = s3d.transform(carriage_bracket(f"{name}_piece"), x=5.97, y=-5.91, z=0, rx=90)
    return s3d.group(name, piece)


def latch_carriage_body(name):
    guide = s3d.transform(guide_plate(f"{name}_guide_plate"), x=-3.18, y=15.24, z=12.7, rz=180)
    latch = s3d.transform(sliding_latch(f"{name}_sliding_latch"), x=21.59, y=15.24, z=-59.69, rz=90)
    return s3d.group(name, guide, latch)


def carriage_bracket(
    name,
    width=22.86,
    depth=101.6,
    height=113.41,
    channel_wall=5.461,
    channel_height=56.261,
    upright_width=40.64,
    upright_wall=5.08,
    cap=6.35,
    window_height=50.8,
    pin_d=1.27,
):
    base_top = -height / 2 + channel_height
    body = s3d.at(s3d.extrude(name, s3d.rect(width, depth), channel_height), z=-height / 2)
    body = channel_opening(body, width - 2 * channel_wall, channel_height - channel_wall, depth)
    upright = s3d.at(s3d.extrude("upright", s3d.rect(width, upright_width), height / 2 - base_top), z=base_top)
    upright = window_opening(
        upright, width, upright_width - 2 * upright_wall, window_height, height / 2 - cap - window_height
    )
    body = s3d.join(body, upright)
    return pin_hole(body, pin_d, upright_width, upright_wall, height / 2 - cap - window_height / 2)


def channel_opening(ob, gap, rise, length):
    return s3d.pocket(ob, s3d.rect(gap, length), depth=rise, on=s3d.bbox(ob, "-Z"))


def window_opening(ob, width, gap, rise, bottom):
    tool = s3d.at(s3d.extrude("window", s3d.rect(width * 2, gap), rise), z=bottom)
    return s3d.cut(ob, tool)


def pin_hole(ob, diameter, span, wall, elevation):
    frame = s3d.Frame((0, -span / 2, elevation), (0, -1, 0))
    return s3d.hole(ob, diameter, depth=wall, on=frame)


def guide_plate(name, sx=6.35, sy=40.64, sz=22.86):
    plate = s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
    bore_frame = s3d.Frame((sx / 2, 0, 0), normal=(-1, 0, 0))
    return s3d.hole(plate, 1.27, on=bore_frame, depth=5.08)


def sliding_latch(name, w=30.48, d=45.72, h=170.18, wall=5.08, head=25.4, foot=7.62, relief_z=6.4):
    half = h / 2
    back = -d / 2
    front = d / 2 - wall / 4
    rail = -wall / 4
    inner_back = back + wall
    heel = back + w / 2 - wall / 2
    pts = [
        (back, half),
        (front, half),
        (front, half - head),
        (rail, half - head),
        (rail, -half + head - wall),
        (-rail, -half + head - wall),
        (-rail, -half),
        (heel, -half),
        (heel, -half + wall),
        (heel + wall / 2, -half + wall),
        (heel + wall / 2, relief_z),
        (back, relief_z),
    ]
    body = s3d.extrude(name, s3d.poly(pts), w, both=True)
    body = s3d.at(body, rx=90, rz=90)
    body = circular_relief(body, w, back - wall / 4, relief_z)
    return frame_opening(body, w - 2 * wall, inner_back, rail, h)


def circular_relief(ob, diameter, y, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((diameter / 2, y, z), normal=(1, 0, 0)))


def frame_opening(ob, width, back, front, height):
    tool = s3d.extrude("frame opening", s3d.rect(width, front - back), height, both=True)
    return s3d.cut(ob, s3d.at(tool, y=(front + back) / 2))


def mounting_panel(name):
    return s3d.extrude(name, s3d.rect(12.7, 152.4), 304.8, both=True)
