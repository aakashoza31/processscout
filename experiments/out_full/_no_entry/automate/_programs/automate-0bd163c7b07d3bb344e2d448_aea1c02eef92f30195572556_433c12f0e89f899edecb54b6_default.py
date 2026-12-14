import sand3d as s3d


def twin_rod_linear_carriage():
    guide_rails = guide_rails_body()
    carriage = sliding_carriage(guide_rails, "carriage", x=-25.4, y=-1233.94, z=25.4, rx=90)
    return s3d.assembly("twin_rod_linear_carriage", guide_rails, carriage, carriage=carriage)


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-3037.3, 569.5))
    return carriage


def guide_rails_body():
    guide_rod_1 = s3d.transform(guide_rod("guide_rod_1"), x=25.4, y=0, z=25.4, rx=0, ry=0, rz=0)
    guide_rod_2 = s3d.transform(guide_rod("guide_rod_2"), x=-25.4, y=0, z=25.4, rx=0, ry=0, rz=0)
    return s3d.group("guide_rails", guide_rod_1, guide_rod_2)


def carriage_body(name):
    carriage_piece = s3d.transform(carriage_block(f"{name}_piece"), x=25.4, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, carriage_piece)


def guide_rod(name):
    ob = s3d.extrude(name, s3d.circle(25.4), 3657.6, both=True)
    s3d.hole(ob, 23.81)
    return s3d.at(ob, rx=90)


def carriage_block(name, length=101.6, width=50.8, height=50.8, bore_d=26.99):
    block = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    frames = s3d.grid(2, 1, length / 2, on=block.face("+Y"))
    s3d.hole(block, bore_d, on=frames)
    return block
