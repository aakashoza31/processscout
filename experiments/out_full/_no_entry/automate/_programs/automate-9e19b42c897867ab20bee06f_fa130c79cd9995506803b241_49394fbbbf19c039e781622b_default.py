import sand3d as s3d


def hand_crank():
    base = base_body()
    component4_body = spinning_body(base, "component4_body", y=75, z=130)
    component6_body = crank_handle(component4_body, "component6_body", y=-250, z=-20, rx=90)
    return s3d.assembly("hand_crank", base, component4_body, component6_body)


def base_body():
    turntable_base_piece = turntable_base("turntable_base_piece")
    pivot_post_piece = rod("pivot_post_piece", d=40, length=100)
    turntable_base_piece = s3d.transform(turntable_base_piece, x=0, y=75, z=40)
    pivot_post_piece = s3d.transform(pivot_post_piece, x=0, y=75, z=80)
    return s3d.group("base", turntable_base_piece, pivot_post_piece)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(
        component4_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def crank_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(component6_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def component4_body(name):
    crank_arm_piece = crank_arm(f"{name}_crank_arm")
    arm_bearing_piece = arm_bearing(f"{name}_arm_bearing")
    crank_arm_piece = s3d.transform(crank_arm_piece, x=0, y=-125, z=-20, rx=0, ry=0, rz=0)
    arm_bearing_piece = s3d.transform(arm_bearing_piece, x=0, y=0, z=-20, rx=0, ry=0, rz=0)
    return s3d.group(name, crank_arm_piece, arm_bearing_piece)


def component6_body(name):
    handle_grip_1_piece = handle_grip(f"{name}_handle_grip_1")
    handle_grip_2_piece = handle_grip(f"{name}_handle_grip_2")
    handle_stem_piece = rod(f"{name}_handle_stem", d=40, length=500)
    handle_grip_1_piece = s3d.transform(handle_grip_1_piece, x=0, y=500, z=-20, rx=90, ry=0, rz=0)
    handle_grip_2_piece = s3d.transform(handle_grip_2_piece, x=0, y=0, z=-20, rx=90, ry=0, rz=0)
    handle_stem_piece = s3d.transform(handle_stem_piece, x=0, y=250, z=-20, rx=90, ry=0, rz=0)
    return s3d.group(name, handle_grip_1_piece, handle_grip_2_piece, handle_stem_piece)


def turntable_base(name, diameter=200, base_height=50, hub_diameter=80, hub_height=30):
    base = s3d.at(s3d.cylinder(name, diameter, base_height), z=-base_height + 10)
    hub = s3d.at(s3d.cylinder("hub", hub_diameter, hub_height), z=base_height - hub_height - 10)
    s3d.join(base, hub)
    return base


def handle_grip(name):
    ob = s3d.extrude(name, s3d.circle(80.0), 40.0, both=True)
    s3d.hole(ob, 40.0)
    return s3d.at(ob, rx=90)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def crank_arm(name):
    return s3d.at(s3d.extrude(name, s3d.circle(40.0), 250.0, both=True), rx=90)


def arm_bearing(name):
    ob = s3d.extrude(name, s3d.circle(80.0), 40.0, both=True)
    s3d.hole(ob, 40.0)
    return s3d.at(ob)
