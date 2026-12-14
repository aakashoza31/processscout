import sand3d as s3d


def reciprocating_pump():
    shaft_support = shaft_support_body()
    crank_wheel_carrier = crank_arm(shaft_support, "crank_wheel_carrier", x=-0.06, y=-9.14, z=54.83, rx=90)
    connecting_link = link(crank_wheel_carrier, "connecting_link", x=8.34, y=-2.27, z=-13.05, rz=-21.88)
    wrist_pin_carrier = wrist_pin_mount(connecting_link, "wrist_pin_carrier", y=-22.39, z=-0.8)
    piston_rod_carrier = piston_rod_mount(wrist_pin_carrier, "piston_rod_carrier", z=-0.61, rx=-180, rz=21.88)
    cylinder_carrier = cylinder(piston_rod_carrier, "cylinder_carrier", y=14.25, z=-0.71, rx=90)
    return s3d.assembly(
        "reciprocating_pump",
        shaft_support,
        crank_wheel_carrier,
        connecting_link,
        wrist_pin_carrier,
        piston_rod_carrier,
        cylinder_carrier,
    )


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_wheel_carrier = s3d.at(crank_wheel_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", crank_wheel_carrier, frame, kind="continuous")
    return crank_wheel_carrier


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    connecting_link = s3d.at(connecting_link_body(name), on=frame)
    s3d.joint(f"{name}_slide", connecting_link, frame, kind="prismatic", range=(0, 16.1))
    s3d.joint(f"{name}_spin", connecting_link, frame, kind="continuous")
    return connecting_link


def wrist_pin_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wrist_pin_carrier = s3d.at(wrist_pin_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", wrist_pin_carrier, frame, kind="prismatic", range=(-0.4, 0.4))
    s3d.joint(f"{name}_spin", wrist_pin_carrier, frame, kind="continuous")
    return wrist_pin_carrier


def piston_rod_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    piston_rod_carrier = s3d.at(piston_rod_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", piston_rod_carrier, frame, kind="prismatic", range=(-0.6, 0.6))
    s3d.joint(f"{name}_spin", piston_rod_carrier, frame, kind="continuous")
    return piston_rod_carrier


def cylinder(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cylinder_carrier = s3d.at(cylinder_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", cylinder_carrier, frame, kind="prismatic", range=(-0.4, 0))
    return cylinder_carrier


def shaft_support_body():
    drive_shaft_piece = drive_shaft("shaft_support_piece", d=5.19, length=10.6)
    drive_shaft_piece = s3d.transform(drive_shaft_piece, x=-0.06, y=-3.84, z=54.83)
    return s3d.group("shaft_support", drive_shaft_piece)


def crank_wheel_carrier_body(name):
    crank_wheel_carrier_crank_pin = s3d.transform(
        crank_pin(f"{name}_crank_pin", d=3.48, length=16.1), x=8.34, y=-2.27, z=-5, rx=90
    )
    crank_wheel_carrier_crank_wheel = s3d.transform(
        crank_wheel(f"{name}_crank_wheel"), x=0.07, y=-0.02, z=-2.5, rx=90, rz=74.81
    )
    return s3d.group(name, crank_wheel_carrier_crank_pin, crank_wheel_carrier_crank_wheel)


def connecting_link_body(name):
    connecting_link_piece = s3d.transform(connecting_rod(f"{name}_piece"), y=-11.52, z=-0.8, rx=-90)
    return s3d.group(name, connecting_link_piece)


def wrist_pin_carrier_body(name):
    wrist_pin_carrier_piece = s3d.transform(rod(f"{name}_piece", d=1.85, length=3.7), z=-0.61, rx=90)
    return s3d.group(name, wrist_pin_carrier_piece)


def piston_rod_carrier_body(name):
    piston_rod_carrier_piece = s3d.transform(piston_rod(f"{name}_piece"), y=14.25, z=-0.71, rx=90)
    return s3d.group(name, piston_rod_carrier_piece)


def cylinder_carrier_body(name):
    cylinder_carrier_piece = s3d.transform(pump_cylinder(f"{name}_piece"), z=1.69)
    return s3d.group(name, cylinder_carrier_piece)


def drive_shaft(name, d=5.19, length=10.6):
    return rod(name, d, length)


def crank_pin(name, d=3.48, length=16.1):
    return rod(name, d, length)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def wrist_pin(name, d=1.85, length=3.7):
    return rod(name, d, length)


def piston_rod(name, d=5.81, length=35, bore_d=2.06, bore_z=14.25, slot_half_width=0.9, slot_bottom=12.8):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    clevis_slot(ob, d, slot_half_width * 2, length / 2, slot_bottom)
    cross_bore(ob, bore_d, d, bore_z)
    return ob


def crank_wheel(name, diameter=41.7, thickness=5, small_d=3.82, large_d=5.58, offset=8.57):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    s3d.hole(wheel, large_d, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0)), depth=thickness)
    s3d.hole(wheel, small_d, on=s3d.Frame((0, 0, offset), normal=(0, -1, 0)), depth=thickness)
    return wheel


def connecting_rod(name, length=25.55, width=3.91, thickness=1.6):
    big_d = width
    small_d = 2.52
    bore_d = 2.06
    big_z = -10.82
    small_z = length / 2 - small_d / 2
    web_width = 1.22
    big_eye = s3d.at(s3d.extrude("big_eye", s3d.circle(big_d), thickness, both=True), rx=90, z=big_z)
    small_eye = s3d.at(s3d.extrude("small_eye", s3d.circle(small_d), thickness, both=True), rx=90, z=small_z)
    web = s3d.at(
        s3d.extrude("web", s3d.rect(web_width, thickness), small_z - big_z, both=True), z=(small_z + big_z) / 2
    )
    ob = s3d.join(big_eye, small_eye, web)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), thickness + 1, both=True), rx=90, z=big_z)
    s3d.cut(ob, bore)
    return ob


def pump_cylinder(name):
    ob = s3d.extrude(name, s3d.circle(15.28), 37.5, both=True)
    s3d.hole(ob, 13.3)
    return s3d.at(ob)


def clevis_slot(rod, diameter, width, top, bottom):
    tool = s3d.at(s3d.extrude("clevis_slot", s3d.rect(diameter, width), top - bottom), z=bottom)
    s3d.cut(rod, tool)


def cross_bore(rod, diameter, shaft_diameter, height):
    frame = s3d.Frame(origin=(0, shaft_diameter / 2, height), normal=(0, 1, 0))
    s3d.hole(rod, diameter, on=frame)
