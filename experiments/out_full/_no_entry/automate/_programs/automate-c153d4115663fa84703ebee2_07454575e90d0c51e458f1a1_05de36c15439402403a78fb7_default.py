import sand3d as s3d


def linear_rotary_guide():
    fixed_support = fixed_support_body()
    moving_spindle = spindle(fixed_support, "moving_spindle", y=-12.5, z=10.92, rz=90)
    return s3d.assembly("linear_rotary_guide", fixed_support, moving_spindle)


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    moving_spindle = s3d.at(moving_spindle_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", moving_spindle, frame, kind="prismatic", range=(-4, 40))
    s3d.joint(f"{name}_spin", moving_spindle, frame_2, kind="continuous")
    return moving_spindle


def fixed_support_body():
    guide_block_piece = guide_block("fixed_support_piece")
    guide_block_piece = s3d.transform(guide_block_piece, z=28.9)
    return s3d.group("fixed_support", guide_block_piece)


def moving_spindle_body(name):
    shaft_piece = shaft(f"{name}_piece")
    shaft_piece = s3d.transform(shaft_piece, x=0, y=0, z=-12.5, rx=90, ry=0, rz=0)
    return s3d.group(name, shaft_piece)


def guide_block(name, w=19.97, d=25, h=57.85, slot_d=15, slot_l=51.07):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.extrude("opening", s3d.slot(slot_l, slot_d), d, both=True)
    opening = s3d.at(opening, rx=90, ry=90, z=0.055)
    s3d.cut(block, opening)
    return block


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(13.81), 25.0, both=True), rx=90)
