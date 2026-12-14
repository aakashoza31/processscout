import sand3d as s3d


def hinged_blocks():
    fixed_block = fixed_block_body()
    turning_block = block(fixed_block, "turning_block", x=0.01, z=18.65, rx=90)
    return s3d.assembly("hinged_blocks", fixed_block, turning_block)


def block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turning_block = s3d.at(turning_block_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", turning_block, frame, kind="continuous")
    return turning_block


def fixed_block_body():
    rectangular_block_1 = s3d.transform(
        rectangular_block("fixed_block_piece"), x=0.01, y=-12.7, z=18.65, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_block", rectangular_block_1)


def turning_block_body(name):
    turning_block_piece = s3d.transform(rectangular_block(f"{name}_piece"), x=0, y=0, z=-12.7, rx=90, ry=0, rz=0)
    return s3d.group(name, turning_block_piece)


def rectangular_block(name):
    return s3d.extrude(name, s3d.rect(35.52, 25.4), 37.22, both=True)
