import sand3d as s3d


def sliding_workholding_fixture():
    fixed_base = fixed_base_body()
    sliding_carriage = carriage(fixed_base, "sliding_carriage", x=133.27, y=-263.99, z=18.03, ry=90)
    return s3d.assembly("sliding_workholding_fixture", fixed_base, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-333.3, 66.7))
    return sliding_carriage


def fixed_base_body():
    guide_rail_1 = s3d.transform(block("guide_rail_1", 600, 18, 120), x=-0.04, y=-290.99, z=78.03)
    guide_rail_2 = s3d.transform(block("guide_rail_2", 600, 18, 120), x=-0.04, y=-272.99, z=78.03)
    base_plate = s3d.transform(block("base_plate", 600, 600, 18), x=-0.04, y=0.01, z=9.03)
    guide_rail_3 = s3d.transform(block("guide_rail_3", 600, 18, 120), x=-0.04, y=291.01, z=78.03)
    return s3d.group("fixed_base", guide_rail_1, guide_rail_2, base_plate, guide_rail_3)


def sliding_carriage_body(name):
    upright_support = s3d.transform(block(f"{name}_upright_support", 18, 150, 182), x=-91, y=93, z=-84, ry=90)
    slotted_plate_piece = s3d.transform(slotted_plate(f"{name}_slotted_plate"), x=-100, y=9, z=0, ry=-90)
    carriage_platform_piece = s3d.transform(block(f"{name}_carriage_platform", 175, 150, 18), x=-9, y=93, z=12.5, ry=90)
    return s3d.group(name, upright_support, slotted_plate_piece, carriage_platform_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def slotted_plate(name, w=200, t=18, h=200, slot_d=6.5):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    tool = s3d.at(s3d.extrude("slot_tool", s3d.slot(120, slot_d), t, both=True), rx=90, z=-40)
    s3d.cut(plate, tool)
    return plate
