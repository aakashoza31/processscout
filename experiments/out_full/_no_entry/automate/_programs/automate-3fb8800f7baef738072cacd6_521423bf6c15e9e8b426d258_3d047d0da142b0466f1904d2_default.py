import sand3d as s3d


def linear_slide():
    fixed_rod = fixed_rod_body()
    sliding_carriage = carriage(fixed_rod, "sliding_carriage", x=5.7, y=-2.8, z=54.96)
    return s3d.assembly("linear_slide", fixed_rod, sliding_carriage, sliding_carriage=sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide = s3d.at(sliding_carriage_body(f"{name}_slide"), on=frame)
    s3d.joint(f"{name}_slide", slide, frame, kind="prismatic", range=(0, 13.1))
    return s3d.assembly(name, slide, slide=slide)


def fixed_rod_body():
    guide_rod_piece = s3d.transform(guide_rod("guide_rod_piece"), x=5.7, y=-2.8, z=54.96, rx=0, ry=0, rz=0)
    return s3d.group("fixed_rod", guide_rod_piece)


def sliding_carriage_body(name):
    sliding_carriage_piece = s3d.transform(slide_block(f"{name}_piece"), x=-5.7, y=2.83, z=-27.78, rx=0, ry=0, rz=0)
    return s3d.group(name, sliding_carriage_piece)


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(21.43), 25.0, both=True))


def slide_block(name, x=62.2, y=56.45, z=54.36, bore_d=26.28):
    block = s3d.extrude(name, s3d.rect(x, y), z, both=True)
    s3d.hole(block, bore_d, on=(5.7, -2.83))
    s3d.fillet(block, 5.08, edges="top")
    return block
