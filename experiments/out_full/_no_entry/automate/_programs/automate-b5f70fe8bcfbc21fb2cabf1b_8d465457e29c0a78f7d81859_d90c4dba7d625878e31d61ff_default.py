import sand3d as s3d


def adjustable_rack():
    part_a = part_a_body()
    front_crossbar = rack(part_a, "front_crossbar", x=153.67, y=127, z=749.19, rx=90, ry=-10.59, rz=-90)
    rear_crossbar = rack(part_a, "rear_crossbar", x=95.29, y=-152.4, z=749.19, ry=-90, range=(-88.9, 0))
    upper_crossbar = rack(part_a, "upper_crossbar", x=-126.53, y=406.4, z=749.19, ry=90, range=(0, 31.3))
    lower_crossbar = rack(part_a, "lower_crossbar", x=108.08, y=-431.8, z=749.19, ry=-90, range=(-76.1, 0))
    return s3d.assembly("adjustable_rack", part_a, front_crossbar, rear_crossbar, upper_crossbar, lower_crossbar)


def rack(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-30.5, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crossbar = s3d.at(crossbar_body(name), on=frame)
    s3d.joint(f"{name}_slide", crossbar, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", crossbar, frame, kind="continuous")
    return crossbar


def part_a_body():
    support_rail_1 = s3d.transform(support_rail("support_rail_1"), x=-65.53, y=401.6, z=533.39, rx=-90)
    support_rail_2 = s3d.transform(support_rail("support_rail_2"), x=171.47, z=749.19)
    return s3d.group("part_a_body", support_rail_1, support_rail_2)


def crossbar_body(name):
    piece = s3d.transform(crossbar(f"{name}_piece"), z=139.7, rx=90)
    return s3d.group(name, piece)


def support_rail(name, diameter=25.4, length=1066.8, bore_d=15.88, bore_depth=12.7, pitch=279.4):
    rail = s3d.extrude("rail", s3d.circle(diameter), length, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    face = s3d.Frame(origin=(-diameter / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(rail, bore_d, depth=bore_depth, on=s3d.grid(1, 4, 0, pitch, on=face).move(y=-1.5 * pitch))
    return rail


def crossbar(name):
    ob = s3d.extrude(name, s3d.circle(15.88), 279.4, both=True)
    s3d.hole(ob, 12.83)
    return s3d.at(ob, rx=90)
