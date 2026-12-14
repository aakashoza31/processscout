import sand3d as s3d


def sliding_block_mechanism():
    base = base_body()
    slider = sliding_slider(base, "slider", x=-0.03, y=-0.04, z=115.68, rx=180)
    return s3d.assembly("sliding_block_mechanism", base, slider)


def sliding_slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slider = s3d.at(slider_body(name), on=frame)
    s3d.joint(f"{name}_slide", slider, frame, kind="prismatic", range=(-65.7, 0))
    return slider


def base_body():
    block_1 = s3d.transform(block("block_1"), x=-0.03, y=-0.04, z=90.68, rx=0, ry=0, rz=0)
    return s3d.group("base", block_1)


def slider_body(name):
    piece = s3d.transform(block(f"{name}_piece"), x=0, y=0, z=90.71, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def block(name):
    return s3d.extrude(name, s3d.rect(94.62, 85.21), 50.0, both=True)
