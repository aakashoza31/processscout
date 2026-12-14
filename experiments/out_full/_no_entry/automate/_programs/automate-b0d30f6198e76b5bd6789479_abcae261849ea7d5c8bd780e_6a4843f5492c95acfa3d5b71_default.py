import sand3d as s3d


def rotary_clamp():
    bracket_support = bracket_support_body()
    block_rotor = rotor(bracket_support, "block_rotor", x=0.02, y=-28.95, z=49.99, rx=-180)
    return s3d.assembly("rotary_clamp", bracket_support, block_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    block_rotor = s3d.at(block_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", block_rotor, frame, kind="continuous")
    return block_rotor


def bracket_support_body():
    bracket_piece = s3d.transform(support_bracket("support_bracket"), x=0.02, y=15.05, z=294.99)
    return s3d.group("bracket_support", bracket_piece)


def block_rotor_body(name):
    block_rotor_piece = s3d.transform(rotating_block(f"{name}_piece"), z=-224.5)
    return s3d.group(name, block_rotor_piece)


def support_bracket(
    name,
    width=300,
    depth=288,
    height=590,
    web_width=197,
    web_depth=88,
    top_depth=233,
    top_thickness=90,
    foot_thickness=50,
):
    web = s3d.at(
        s3d.extrude(name, s3d.rect(web_width, web_depth), height),
        y=(depth - web_depth) / 2,
        z=-height / 2,
    )
    top = s3d.at(
        s3d.extrude("top_flange", s3d.rect(web_width, top_depth), top_thickness),
        y=(depth - top_depth) / 2,
        z=height / 2 - top_thickness,
    )
    foot_depth = depth - web_depth
    bottom = s3d.at(
        s3d.extrude("bottom_flange", s3d.rect(width, foot_depth), foot_thickness),
        y=-web_depth / 2,
        z=-height / 2,
    )
    return s3d.join(web, top, bottom)


def rotating_block(name):
    return s3d.extrude(name, s3d.rect(430.0, 260.0), 449.0, both=True)
