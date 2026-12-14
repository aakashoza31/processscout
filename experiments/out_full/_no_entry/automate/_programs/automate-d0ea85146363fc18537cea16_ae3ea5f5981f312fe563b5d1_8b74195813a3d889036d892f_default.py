import sand3d as s3d


def linear_slide():
    stationary_guide = stationary_guide_body()
    sliding_carriage = carriage(stationary_guide, "sliding_carriage", x=7.18, y=50, z=32.11, rx=-90)
    return s3d.assembly("linear_slide", stationary_guide, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slide, frame, kind="prismatic", range=(-40.8, 34.2))
    return slide


def stationary_guide_body():
    guide_rod_piece = s3d.transform(guide_rod("guide_rod"), x=7.18, y=0, z=32.11, rx=0, ry=0, rz=0)
    return s3d.group("stationary_guide", guide_rod_piece)


def sliding_carriage_body(name):
    piece = s3d.transform(slide_block(f"{name}_piece"), x=-7.2, y=11.1, z=-46.7, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 100.0, both=True), rx=90)


def slide_block(name, w=37.77, d=25, h=42.05):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, 8, on=s3d.local(block, 7.2, 0, 11.1, rx=90), depth=d)
    return block
