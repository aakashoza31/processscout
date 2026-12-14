import sand3d as s3d


def adjustable_rod_guide():
    part_a = part_a_body()
    sliding_rod = rod(part_a, "sliding_rod", x=-22.71, y=10.17, z=149.98)
    return s3d.assembly("adjustable_rod_guide", part_a, sliding_rod)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-30, 30))
    return sliding_rod


def part_a_body():
    linear_guide_rail_piece = linear_guide_rail("part_a_body_linear_guide_rail")
    linear_guide_rail_piece = s3d.transform(linear_guide_rail_piece, x=0.01, y=-21.85, z=20.63, rx=0, ry=0, rz=0)
    shaft_support_bracket_piece = shaft_support_bracket("part_a_body_shaft_support_bracket")
    shaft_support_bracket_piece = s3d.transform(
        shaft_support_bracket_piece, x=-22.71, y=7.67, z=14.77, rx=90, ry=0, rz=0
    )
    return s3d.group("part_a_body", linear_guide_rail_piece, shaft_support_bracket_piece)


def sliding_rod_body(name):
    sliding_rod_piece = guide_rod(f"{name}_piece")
    sliding_rod_piece = s3d.transform(sliding_rod_piece, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, sliding_rod_piece)


def linear_guide_rail(
    name,
    length=180,
    width=20,
    height=30,
    bore_d=5,
    foot_h=5,
    lip_h=2,
    slot_h=6,
    end_wall=5,
    bore_inset=5.5,
):
    rail = s3d.extrude(name, s3d.rect(length, width), height / 2)
    foot = s3d.at(s3d.extrude("foot", s3d.rect(length, width / 2), foot_h), y=width / 4, z=-height / 2)
    web_h = slot_h + 2 * lip_h
    web = s3d.at(s3d.extrude("web", s3d.rect(length, width / 4), web_h), y=width / 8, z=-web_h)
    rail = s3d.join(rail, foot, web)
    rail = guide_slot(rail, length - 2 * end_wall, slot_h, width, -web_h / 2)
    rail = mounting_bores(rail, bore_d, length - 2 * bore_inset, width, height / 4)
    return rail


def guide_slot(rail, length, height, width, z):
    return s3d.pocket(
        rail,
        s3d.rect(length, height),
        depth=width,
        on=s3d.Frame((0, width / 2, z), normal=(0, 1, 0)),
    )


def mounting_bores(rail, diameter, pitch, width, z):
    return s3d.hole(rail, diameter, depth=width, on=s3d.grid(2, 1, pitch).move(y=width / 2, z=z).turn(rx=90))


def shaft_support_bracket(
    name,
    w=63.48,
    d=10,
    h=48.48,
    flange_t=5,
    overhang=10,
    shaft_d=25.48,
    split_w=4,
    mounting_d=4,
    clamp_d=5,
    clamp_edge=4.5,
):
    web_w = w - 2 * overhang
    web_h = h - flange_t
    flange = s3d.at(s3d.extrude(name, s3d.rect(w, d), flange_t, both=True), z=(h - flange_t) / 2)
    web = s3d.at(s3d.extrude("web", s3d.rect(web_w, d), web_h, both=True), z=-flange_t / 2)
    part = s3d.join(flange, web)
    drill_mounts(part, mounting_d, w - overhang, h / 2, flange_t)
    drill_shaft(part, shaft_d, d, -flange_t / 2)
    split_h = h / 2 - flange_t / 2
    split_tool = s3d.at(s3d.extrude("split", s3d.rect(split_w, d), split_h), z=-h / 2)
    part = s3d.cut(part, split_tool)
    drill_clamp(part, clamp_d, web_w, -h / 2 + clamp_edge)
    return part


def drill_mounts(part, diameter, pitch, top, depth):
    return s3d.hole(part, diameter, depth=depth, on=s3d.grid(2, 1, pitch).move(z=top))


def drill_shaft(part, diameter, depth, height):
    return s3d.hole(part, diameter, depth=depth, on=s3d.Frame((0, depth / 2, height), normal=(0, 1, 0)))


def drill_clamp(part, diameter, width, height):
    return s3d.hole(part, diameter, depth=width, on=s3d.Frame((width / 2, 0, height), normal=(1, 0, 0)))


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 300.0, both=True), rx=90)
