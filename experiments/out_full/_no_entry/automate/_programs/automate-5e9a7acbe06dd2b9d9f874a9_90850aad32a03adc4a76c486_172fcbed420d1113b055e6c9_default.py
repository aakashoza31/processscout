import sand3d as s3d


def sliding_shutter():
    fixed_backplate = fixed_backplate_body()
    short_slide = shutter_rail(fixed_backplate, "short_slide", x=79.98, y=-19.99, z=140.12)
    long_slide = shutter_panel(fixed_backplate, "long_slide", x=79.98, y=-19.99, z=280.12)
    return s3d.assembly("sliding_shutter", fixed_backplate, short_slide, long_slide)


def shutter_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    short_slide = s3d.at(short_slide_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", short_slide, frame, kind="prismatic", range=(-115.1, 234.9))
    return short_slide


def shutter_panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    long_slide = s3d.at(long_slide_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", long_slide, frame, kind="prismatic", range=(-165.1, 4.9))
    return long_slide


def fixed_backplate_body():
    backing_plate_piece = backing_plate("a_backing_plate")
    backing_plate_piece = s3d.transform(backing_plate_piece, x=-0.02, y=0.01, z=199.99, rx=0, ry=0, rz=0)
    return s3d.group("fixed_backplate", backing_plate_piece)


def short_slide_body(name):
    short_slide_piece = short_slide_bar(f"{name}_piece")
    short_slide_piece = s3d.transform(short_slide_piece, x=-80, y=15, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, short_slide_piece)


def long_slide_body(name):
    long_slide_piece = long_slide_panel(f"{name}_piece")
    long_slide_piece = s3d.transform(long_slide_piece, x=-80, y=10, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, long_slide_piece)


def short_slide_bar(name, length=180, width=30, height=50, rebate=10):
    bar = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    end_rebates(bar, length, width, rebate)
    return bar


def end_rebates(bar, length, width, rebate):
    frames = s3d.grid(2, 1, length - rebate, on=bar.face("top").move(y=-(width - rebate) / 2))
    s3d.pocket(bar, s3d.rect(rebate, rebate), on=frames)


def long_slide_panel(name, w=180, t=20, h=230):
    step = w - 20
    half_t = t / 2
    lower = s3d.at(s3d.extrude("lower", s3d.rect(step, half_t), h, both=True), y=-half_t / 2)
    upper = s3d.at(s3d.extrude("upper", s3d.rect(w, half_t), h, both=True), y=half_t / 2)
    s3d.join(lower, upper)
    return lower


def backing_plate(name, w=200, d=40, h=400, wall=10, floor=5):
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + 2 * wall, -d / 2),
            (-w / 2 + 2 * wall, -d / 2 + wall),
            (-w / 2 + wall, -d / 2 + wall),
            (-w / 2 + wall, 0),
            (w / 2 - wall, 0),
            (w / 2 - wall, -d / 2 + wall),
            (w / 2 - 2 * wall, -d / 2 + wall),
            (w / 2 - 2 * wall, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    plate = s3d.extrude(name, profile, h, both=True)
    return close_bottom(plate, w, d, h, floor)


def close_bottom(plate, w, d, h, thickness):
    bottom = s3d.at(s3d.box("bottom", w, d, thickness), z=-h / 2)
    return s3d.join(plate, bottom)
