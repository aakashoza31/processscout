import sand3d as s3d


def bench_press():
    frame_ = frame_body()
    guide_rod = rod(frame_, "guide_rod", x=-7.79, y=-44.45, z=73.2, rx=-90)
    ram_carriage = carriage(frame_, "ram_carriage", x=42.46, y=-44.45, z=27.08, rx=90)
    return s3d.assembly("bench_press", frame_, guide_rod, ram_carriage)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rod = s3d.at(guide_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", guide_rod, frame, kind="prismatic", range=(0, 6.4))
    return guide_rod


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ram_carriage = s3d.at(ram_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", ram_carriage, frame, kind="prismatic", range=(-6.4, 0))
    return ram_carriage


def frame_body():
    side_plate_1 = s3d.transform(side_plate("side_plate_1"), x=31.92, y=-41.27, z=46.39)
    side_plate_2 = s3d.transform(side_plate("side_plate_2"), x=31.92, y=41.28, z=46.39)
    base_plate_piece = s3d.transform(base_plate("base_plate"), x=6.52, y=0, z=6.31)
    return s3d.group("frame", side_plate_1, side_plate_2, base_plate_piece)


def guide_rod_body(name):
    piece = s3d.transform(tie_rod(f"{name}_piece"), x=0, y=0, z=41.28, rx=90)
    return s3d.group(name, piece)


def ram_carriage_body(name):
    tie_rod_piece = s3d.transform(tie_rod(f"{name}_tie_rod"), x=0, y=0, z=-41.28, rx=90)
    press_ram_piece = s3d.transform(press_ram(f"{name}_press_ram"), x=-61.77, y=-0.17, z=-47.62, rx=-90)
    return s3d.group(name, tie_rod_piece, press_ram_piece)


def side_plate(name, w=127, t=6.35, h=92.85):
    x0 = -w / 2
    z0 = -h / 2
    profile = s3d.poly([(x0, z0), (x0 + w, z0), (x0, z0 + h)])
    plate = s3d.extrude(name, profile, t, both=True)
    s3d.hole(plate, 6.35, on=[(-47.63, 10.52), (-47.63, -19.31), (10.54, -19.31)])
    s3d.hole(plate, 6.95, on=(-39.71, 26.81))
    return s3d.at(plate, rx=90)


def tie_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 82.55, both=True), rx=90)


def press_ram(name, length=152.4, depth=12.7, height=19.05):
    bar = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    notch_width = 19.05
    notch_center = -53.975
    notch_depth = height / 2 + 0.83
    notch = s3d.at(
        s3d.extrude("step relief", s3d.rect(notch_width, depth), notch_depth, both=True),
        x=notch_center,
        z=(height / 2 - 0.83) / 2,
    )
    s3d.cut(bar, notch)
    s3d.hole(bar, 6.4, on=s3d.local(bar, x=61.77, y=0, z=0.17, rx=90))
    return bar


def base_plate(name):
    return s3d.extrude(name, s3d.rect(177.8, 76.2), 12.7, both=True)
