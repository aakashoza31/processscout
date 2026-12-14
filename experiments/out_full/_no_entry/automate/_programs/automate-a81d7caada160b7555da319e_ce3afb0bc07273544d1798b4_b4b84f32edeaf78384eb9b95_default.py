import sand3d as s3d


def sliding_block_assembly():
    base_block = base_block_body()
    upper_block = slider(base_block, "upper_block", y=22.5, z=31.3, rx=-90)
    side_block = slider(
        base_block, "side_block", y=-3.1, z=5.9, piece_rx=0, piece_y=-9.75, piece_z=9.75, range=(-3.1, 3.1)
    )
    return s3d.assembly("sliding_block_assembly", base_block, upper_block, side_block)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_y=-9.95, piece_z=-9.56, piece_rx=90, range=(-0.2, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    block = s3d.at(block_body(f"{name}", y=piece_y, z=piece_z, rx=piece_rx), on=frame)
    s3d.joint(f"{name}_slide", block, frame, kind="prismatic", range=range)
    return block


def base_block_body():
    piece = s3d.transform(dovetail_block("dovetail_block_3"), x=0, y=12.75, z=15.65, rx=0, ry=0, rz=0)
    return s3d.group("base_block", piece)


def block_body(name, y=-9.95, z=-9.56, rx=90):
    piece = s3d.transform(dovetail_block(f"{name}_piece"), x=0, y=y, z=z, rx=rx, ry=0, rz=0)
    return s3d.group(name, piece)


def dovetail_block(name, length=25.4, width=31.3, core=19.5, tongue=12.5, neck=6.5, clearance=0.8):
    profile = dovetail_outline(length, width, core, tongue, neck, clearance)
    vertical = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    horizontal = s3d.at(s3d.extrude("cross_profile", profile, width, both=True), rx=180)
    block = s3d.intersect(vertical, horizontal)
    return clear_crossings(block, length, width, core, clearance)


def dovetail_outline(length, width, core, tongue, neck, clearance):
    a = length / 2
    b = width / 2
    c = core / 2
    t = tongue / 2
    n = neck / 2
    g = (tongue + clearance) / 2
    h = (neck + clearance) / 2
    return s3d.poly(
        [(-a, -b), (-h, -b), (-g, -c), (g, -c), (h, -b), (a, -b), (a, c), (n, c), (t, b), (-t, b), (-n, c), (-a, c)]
    )


def clear_crossings(block, length, width, core, clearance):
    depth = (width - core) / 2
    centre = (width + core) / 4
    tool = s3d.transform(
        s3d.extrude("corner_clearance", s3d.rect(length + clearance, depth + clearance), depth + clearance, both=True),
        y=centre,
        z=centre,
    )
    opposite = s3d.transform(s3d.copy(tool), rx=180)
    return s3d.cut(block, tool, opposite)
