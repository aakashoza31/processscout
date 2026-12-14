import sand3d as s3d


def pivoting_block_pair():
    fixed_block = fixed_block_body()
    rotating_block = pivoting_block(fixed_block, "rotating_block", x=-0.02, y=25, z=31.5, rx=-90, ry=-33.16)
    return s3d.assembly("pivoting_block_pair", fixed_block, rotating_block)


def pivoting_block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_block = s3d.at(rotating_block_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_block, frame, kind="continuous")
    return rotating_block


def fixed_block_body():
    large_block = s3d.transform(
        block("fixed_block_piece", sx=35.72, sy=25, sz=51.97), x=-0.02, y=-12.5, z=31.5, ry=-33.16
    )
    return s3d.group("fixed_block", large_block)


def rotating_block_body(name):
    small_block = s3d.transform(block(f"{name}_piece", sx=29.23, sy=25, sz=49.73), z=-12.5, rx=90, rz=33.16)
    return s3d.group(name, small_block)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
