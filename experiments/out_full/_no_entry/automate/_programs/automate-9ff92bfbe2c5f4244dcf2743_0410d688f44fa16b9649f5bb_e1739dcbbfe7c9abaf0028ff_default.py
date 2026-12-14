import math
import sand3d as s3d


def sliding_guide():
    fixed_support = fixed_support_body()
    moving_carrier = carrier(fixed_support, "moving_carrier", x=0.05, y=-3.3, z=12.48, rx=90)
    return s3d.assembly("sliding_guide", fixed_support, moving_carrier)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carrier = s3d.at(moving_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_carrier, frame, kind="prismatic", range=(0, 3.1))
    return moving_carrier


def fixed_support_body():
    guide_block_piece = guide_block("guide_block_piece")
    guide_block_piece = s3d.transform(guide_block_piece, x=0.05, y=-1.6, z=6.23)
    return s3d.group("fixed_support", guide_block_piece)


def moving_carrier_body(name):
    guide_cap_piece = guide_cap(f"{name}_piece")
    guide_cap_piece = s3d.transform(guide_cap_piece, x=0, y=1, z=-4.8, rx=-90)
    return s3d.group(name, guide_cap_piece)


def guide_block(name, w=15, d=15, h=12.5, bore_d=5, corner=4.4, land_h=1.5, land_w=4.4, slope_run=0.9):
    shoulder_z = h / 2 - land_h
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, chamfer=corner), h - land_h), z=-h / 2)
    land = guide_land(land_w, slope_run, land_h, d)
    land = s3d.at(land, z=shoulder_z)
    base = s3d.join(base, land)
    base = blind_bore(base, bore_d, h - land_h)
    return base


def guide_land(width, run, height, length):
    profile = s3d.poly([(-width / 2 - run, 0), (width / 2 + run, 0), (width / 2, height), (-width / 2, height)])
    land = s3d.extrude("guide_land", profile, length, both=True)
    return s3d.at(land, rx=90)


def blind_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.bbox(ob, "-Z"))


def guide_cap(name, width=15, depth=15, height=5, bore_d=5, channel_width=4.5, channel_depth=1.5, draft=30):
    corner = width / (2 + math.sqrt(2))
    cap = s3d.extrude(name, s3d.rect(width, depth, chamfer=corner), height, both=True)
    s3d.hole(cap, bore_d, on=cap.face("top"))
    underside_channel(cap, channel_width, depth, channel_depth, height, draft)
    return cap


def underside_channel(cap, width, length, depth, height, draft):
    spread = 2 * depth * math.tan(math.radians(draft))
    tool = s3d.extrude("channel", s3d.rect(width + spread, length + 2 * spread), depth, taper=draft)
    tool = s3d.at(tool, z=-height / 2)
    s3d.cut(cap, tool)
