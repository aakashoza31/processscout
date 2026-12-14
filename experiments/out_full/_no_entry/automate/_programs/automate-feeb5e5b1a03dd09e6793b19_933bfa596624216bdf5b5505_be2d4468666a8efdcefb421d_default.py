import sand3d as s3d


def ball_handle_tool():
    rod_root = rod_root_body()
    block_carriage = carriage(rod_root, "block_carriage", x=-0.92, y=100.24, z=26.3, rx=-90)
    knob_carriage = handle(rod_root, "knob_carriage", x=-0.92, y=-124.21, z=26.3, rx=-90)
    return s3d.assembly("ball_handle_tool", rod_root, block_carriage, knob_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    block_carriage = s3d.at(block_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", block_carriage, frame, kind="continuous")
    return block_carriage


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    knob_carriage = s3d.at(knob_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", knob_carriage, frame, kind="prismatic", range=(-3.7, 198.6))
    s3d.joint(f"{name}_spin", knob_carriage, frame, kind="continuous")
    return knob_carriage


def rod_root_body():
    shaft_rod_piece = s3d.transform(shaft_rod("shaft_rod_piece"), x=-0.92, y=-26.76, z=26.3)
    return s3d.group("rod_root", shaft_rod_piece)


def block_carriage_body(name):
    block_carriage_piece = s3d.transform(guide_block(f"{name}_piece"), x=1.1, y=-0.42, z=26.77, ry=90, rz=-90)
    return s3d.group(name, block_carriage_piece)


def knob_carriage_body(name):
    knob_carriage_piece = s3d.transform(spherical_knob(f"{name}_piece"), rx=180, rz=-90)
    return s3d.group(name, knob_carriage_piece)


def shaft_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 254.0, both=True), rx=90)


def guide_block(name, w=53.54, d=53.52, h=53.51, bore_d=6.35):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d, on=s3d.Frame((0, -1.1, -0.42), normal=(1, 0, 0)))
    return block


def spherical_knob(name, diameter=52.02, bore_d=6.35):
    ball = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)
    return s3d.hole(ball, bore_d)
