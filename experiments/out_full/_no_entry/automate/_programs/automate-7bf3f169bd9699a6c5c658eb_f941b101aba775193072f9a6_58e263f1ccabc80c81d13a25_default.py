import sand3d as s3d


def garment_rack():
    frame_hub = frame_hub_body()
    upper = rack_rail(frame_hub, "upper", x=-13.67, y=-21.12, z=830.12, rx=-90, ry=-86.57)
    left_hub = corner_hub(frame_hub, "left_hub", x=-219.81, y=-293.76, z=15, ry=-90)
    lower = rack_rail(left_hub, "lower", y=314.8, z=10.15, rx=-90, hub_range=(-1106.9, 293.1), hub_rz=90, hub_z=679.51)
    left_upright = rack_upright(left_hub, "left_upright", x=24.85, z=10.15, ry=-90)
    right_upright = rack_upright(lower.hub, "right_upright", y=-24.85, z=-272.64, rx=-90)
    part_a_body = rack_foot(lower.hub, "part_a_body", x=24.85, z=-272.64, ry=90)
    return s3d.assembly("garment_rack", frame_hub, upper, left_hub, lower, left_upright, right_upright, part_a_body)


def rack_rail(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0, hub_z=0, hub_rz=-180, hub_range=(-427.4, 972.6)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bar = s3d.at(bar_body(f"{stem}_bar"), on=frame)
    s3d.joint(f"{stem}_bar_slide", bar, frame, kind="prismatic", range=(-150, 150))
    hub_frame = s3d.local(bar, 0, 0, hub_z, 0, 0, hub_rz)
    hub = s3d.at(hub_body(f"{stem}_hub"), on=hub_frame)
    s3d.joint(f"{stem}_hub_slide", hub, hub_frame, kind="prismatic", range=hub_range)
    return s3d.assembly(stem, bar, hub, bar=bar, hub=hub)


def corner_hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hub = s3d.at(hub_body(name, y=0, z=-7.35, rx=0, ry=90), on=frame)
    s3d.joint(f"{name}_slide", hub, frame, kind="prismatic", range=(-424.9, 0))
    s3d.joint(f"{name}_spin", hub, frame, kind="continuous")
    return hub


def rack_upright(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upright = s3d.at(upright_body(name), on=frame)
    s3d.joint(f"{name}_slide", upright, frame, kind="prismatic", range=(0, 39.9))
    s3d.joint(f"{name}_spin", upright, frame, kind="continuous")
    return upright


def rack_foot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    foot = s3d.at(part_a_body(name), on=frame)
    s3d.joint(f"{name}_slide", foot, frame, kind="prismatic", range=(-39.8, 0))
    s3d.joint(f"{name}_spin", foot, frame, kind="continuous")
    return foot


def frame_hub_body():
    a = s3d.transform(tube("frame_hub_part_a_1", d=28, length=450, bore=26), x=19.89, y=-293.76, z=15, ry=90)
    connector = s3d.transform(tube_connector("frame_hub_tube_connector_1"), x=2.76, y=427.91, z=811.61, rx=180, ry=3.43)
    return s3d.group("frame_hub", a, connector)


def bar_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=28, length=1500, bore=26))
    return s3d.group(name, piece)


def hub_body(name, y=-17.5, z=-272.64, rx=90, ry=0):
    piece = s3d.transform(tube_connector(f"{name}_piece"), x=17.5, y=y, z=z, rx=rx, ry=ry)
    return s3d.group(name, piece)


def upright_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=28, length=600, bore=26), z=-300)
    return s3d.group(name, piece)


def part_a_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=28, length=450, bore=26), z=225)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def tube_connector(name, width=65, length=100, height=65, outer_d=30, bore_d=28):
    junction_x = -(width - outer_d) / 2
    junction_z = -(height - outer_d) / 2
    reach_x = width - outer_d / 2
    reach_z = height - outer_d / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(outer_d), length, both=True), x=junction_x, z=junction_z, rx=90)
    branch_x = s3d.at(s3d.extrude("x_branch", s3d.circle(outer_d), reach_x), x=junction_x, z=junction_z, ry=90)
    branch_z = s3d.at(s3d.extrude("z_branch", s3d.circle(outer_d), reach_z), x=junction_x, z=junction_z)
    body = s3d.join(body, branch_x, branch_z)
    return connector_bores(body, bore_d, junction_x, junction_z, length, reach_x, reach_z)


def connector_bores(body, diameter, x, z, length, reach_x, reach_z):
    body = s3d.hole(body, diameter, on=s3d.Frame((x, -length / 2, z), normal=(0, -1, 0)))
    body = s3d.hole(body, diameter, on=s3d.Frame((x + reach_x, 0, z), normal=(1, 0, 0)), depth=reach_x)
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, z + reach_z)), depth=reach_z)
