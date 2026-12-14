import sand3d as s3d


def part_a_assembly():
    fixed_uprights = fixed_uprights_body()
    crossbar_carriage = sliding_upright_rail(fixed_uprights, "crossbar_carriage", x=-202.83, y=-13.41, z=304.77)
    sliding_upright = sliding_upright_rail(
        fixed_uprights, "sliding_upright", x=202.86, y=-11.96, z=124.12, range=(-243.5, 181.7)
    )
    crossbar_bracket = bracket(crossbar_carriage, "crossbar_bracket", x=25.4, z=424.18)
    return s3d.assembly("part_a_assembly", fixed_uprights, crossbar_carriage, sliding_upright, crossbar_bracket)


def sliding_upright_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-424.2, 1)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail = s3d.at(upright_rail_body(name), on=frame)
    s3d.joint(f"{name}_slide", rail, frame, kind="prismatic", range=range)
    return rail


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body = s3d.at(crossbar_bracket_body(name), on=frame)
    s3d.joint(f"{name}_slide", bracket_body, frame, kind="prismatic", range=(-464.7, 0))
    return bracket_body


def fixed_uprights_body():
    upright_rail_1 = s3d.transform(upright_rail("upright_rail_1"), x=-215.53, y=-0.71, z=304.77)
    upright_rail_2 = s3d.transform(upright_rail("upright_rail_2"), x=190.16, y=0.74, z=729.99)
    return s3d.group("fixed_uprights", upright_rail_1, upright_rail_2)


def upright_rail_body(name):
    piece = s3d.transform(upright_rail(f"{name}_piece"), x=12.7, y=12.7, z=424.18)
    return s3d.group(name, piece)


def crossbar_bracket_body(name):
    piece = s3d.transform(top_crossbar(f"{name}_piece"), x=177.8, y=12.7, z=236.14)
    return s3d.group(name, piece)


def upright_rail(name):
    return s3d.extrude(name, s3d.rect(25.4, 25.4), 609.6, both=True)


def top_crossbar(name, width=355.6, depth=25.4, height=152.4):
    leg = (width - (width - 50.8)) / 2
    beam_h = height - 127
    beam = s3d.at(s3d.extrude("beam", s3d.rect(width, depth), beam_h, both=True), z=height / 2 - beam_h / 2)
    post = s3d.extrude("post", s3d.rect(leg, depth), height - beam_h, both=True)
    post = s3d.at(post, x=width / 2 - leg / 2, z=-(height - beam_h) / 2 + height / 2 - beam_h)
    other = s3d.transform(s3d.copy(post), mirror="x")
    return s3d.join(beam, post, other)
