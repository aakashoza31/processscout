import math
import sand3d as s3d


def hinged_clamp():
    fixed_jaw = fixed_jaw_body()
    swinging_jaw = jaw(fixed_jaw, "swinging_jaw", x=-0.03, y=-0.01, z=42.43, rx=-90)
    return s3d.assembly("hinged_clamp", fixed_jaw, swinging_jaw)


def jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_jaw = s3d.at(swinging_jaw_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_jaw, frame, kind="continuous")
    return swinging_jaw


def fixed_jaw_body():
    clamp_block_2 = s3d.transform(clamp_block("clamp_block_2"), x=-0.03, y=-40.6, z=42.43, rx=180, ry=0, rz=0)
    return s3d.group("fixed_jaw", clamp_block_2)


def swinging_jaw_body(name):
    piece = s3d.transform(clamp_block(f"{name}_piece"), x=0, y=0, z=40.59, rx=90, ry=0, rz=6.86)
    return s3d.group(name, piece)


def clamp_block(name, w=128.21, d=81.18, h=70.09, end_w=122.32, draft_angle=3):
    inset = (w - end_w) / 2
    draft_length = inset / math.tan(math.radians(draft_angle))
    block = s3d.extrude(name, s3d.rect(w, h), draft_length, taper=draft_angle)
    block = s3d.at(block, rx=-90, y=-d / 2)
    end = s3d.extrude("straight", s3d.rect(end_w, h - 2 * inset), d - draft_length)
    end = s3d.at(end, rx=-90, y=-d / 2 + draft_length)
    return s3d.join(block, end)
