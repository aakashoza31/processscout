import sand3d as s3d


def arbor_press():
    part_d = part_d_body()
    ram_carriage = carriage(part_d, "ram_carriage", x=-36.77, y=-13.9, z=114.3)
    return s3d.assembly("arbor_press", part_d, ram_carriage, ram_carriage=ram_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ram_carriage = s3d.at(ram_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", ram_carriage, frame, kind="prismatic", range=(-76.2, 0))
    return ram_carriage


def part_d_body():
    press_block_piece = s3d.transform(press_block("press_block_piece"), x=35.3, y=-13.9, z=104.77, rx=90)
    frame_leg_1 = s3d.transform(frame_leg("frame_leg_1"), x=-73.28, y=-13.9, z=76.2, rz=180)
    press_bed_piece = s3d.transform(press_bed("press_bed_piece"), x=-0.26, y=-13.9, z=104.77, rx=90)
    frame_leg_2 = s3d.transform(frame_leg("frame_leg_2"), x=73.25, y=13.89, z=63.46)
    return s3d.group("part_d_body", press_block_piece, frame_leg_1, press_bed_piece, frame_leg_2)


def ram_carriage_body(name):
    ram_piece = s3d.transform(ram(f"{name}_piece"), rx=90)
    return s3d.group(name, ram_piece)


def ram(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 76.2, both=True), rx=90)


def press_block(name):
    return s3d.extrude(name, s3d.rect(25.4, 76.2), 25.4, both=True)


def frame_leg(name, width=19.05, depth=76.2, height=127, radius=5.08):
    leg = s3d.extrude(name, s3d.rect(width, depth, r=radius), height, both=True)
    leg = s3d.chamfer(leg, radius, edges="top")
    return rebate(leg, width, depth, width, height / 4 - width / 6)


def rebate(leg, width, depth, height, elevation):
    tool = s3d.at(s3d.box("rebate", width, depth + width, height), x=-width / 2, z=elevation - height / 2)
    return s3d.cut(leg, tool)


def press_bed(name, w=146.05, t=19.05, h=76.2, bore_d=25.4, opening=25.4):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), t, both=True), x=-36.51, rx=90)
    square = s3d.at(s3d.extrude("square_opening", s3d.rect(opening, opening), t, both=True), x=35.56, rx=90)
    return s3d.cut(plate, bore, square)
