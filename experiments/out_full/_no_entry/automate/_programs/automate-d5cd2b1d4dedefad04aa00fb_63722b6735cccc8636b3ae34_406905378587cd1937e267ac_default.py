import sand3d as s3d


def telescoping_rail():
    fixed_rail = fixed_rail_body()
    sliding_rail = rail(fixed_rail, "sliding_rail", y=-1.25, z=0.03)
    return s3d.assembly("telescoping_rail", fixed_rail, sliding_rail)


def rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rail = s3d.at(sliding_rail_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_rail, frame, kind="prismatic", range=(-35.6, 35.6))
    return sliding_rail


def fixed_rail_body():
    inner_rail_piece = s3d.transform(inner_rail("inner_rail_piece"), y=-3.85, z=177.83)
    return s3d.group("fixed_rail", inner_rail_piece)


def sliding_rail_body(name):
    sliding_rail_piece = s3d.transform(outer_rail(f"{name}_piece"), y=1.21, z=177.8, rx=180, rz=180)
    return s3d.group(name, sliding_rail_piece)


def inner_rail(name):
    return s3d.extrude(name, s3d.rect(24.13, 5.21), 355.6, both=True)


def outer_rail(name, width=45.97, depth=12.83, length=355.6):
    wall = 5.08
    web = wall
    inner_width = width - 2 * wall
    channel = s3d.extrude(name, s3d.rect(width, depth), length, both=True)
    opening_depth = depth - web
    opening = s3d.extrude("channel_opening", s3d.rect(inner_width, opening_depth), length, both=True)
    opening = s3d.at(opening, y=-depth / 2 + opening_depth / 2)
    s3d.cut(channel, opening)
    return channel
