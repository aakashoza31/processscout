import sand3d as s3d


def roller_track_assembly():
    rail_support = rail_support_body()
    left_roller_carriage = roller_carriage(
        rail_support, "left_roller_carriage", x=-0.8, y=-1.66, z=44.31, rx=90, ry=-4.76
    )
    right_roller_carriage = roller_carriage(
        rail_support, "right_roller_carriage", x=-76.74, y=-1.66, z=37.99, rx=90, ry=-4.76
    )
    return s3d.assembly("roller_track_assembly", rail_support, left_roller_carriage, right_roller_carriage)


def roller_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(roller_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-19.6, 16.2))
    return carriage


def rail_support_body():
    rail = s3d.transform(u_channel_rail("u_channel_rail"), x=-0.01, y=1.18, z=34.82, ry=-4.76)
    pin_1 = s3d.transform(clevis_pin("clevis_pin_1"), x=-0.8, y=0.04, z=44.31, rx=180, ry=-4.76)
    pin_2 = s3d.transform(clevis_pin("clevis_pin_2"), x=75.13, y=0.04, z=50.64, rx=180, ry=-4.76)
    pin_3 = s3d.transform(clevis_pin("clevis_pin_3"), x=-76.74, y=0.04, z=37.99, rx=180, ry=-4.76)
    washer_1 = s3d.transform(washer("washer_1"), x=75.13, y=17.85, z=50.64, ry=-4.76)
    follower_1 = s3d.transform(cam_follower("cam_follower_1"), x=75.13, y=1.12, z=50.64, ry=-4.76)
    washer_2 = s3d.transform(washer("washer_2"), x=75.13, y=-14.43, z=50.64, ry=-4.76)
    return s3d.group("rail_support", rail, pin_1, pin_2, pin_3, washer_1, follower_1, washer_2)


def roller_carriage_body(name):
    piece = s3d.transform(cam_follower(f"{name}_piece"), rx=90)
    return s3d.group(name, piece)


def u_channel_rail(name, length=228.6, width=50.8, height=50.8, wall=6.35, hole_d=12.7):
    base = s3d.at(
        s3d.extrude(name + "_web", s3d.rect(length, width - 2 * wall), wall, both=True), z=-height / 2 + wall / 2
    )
    flange = s3d.at(s3d.extrude(name + "_flange", s3d.rect(length, wall), height, both=True), y=width / 2 - wall / 2)
    other = s3d.transform(s3d.copy(flange), mirror="y")
    rail = s3d.join(base, flange, other)
    frames = s3d.grid(3, 2, length * 2 / 6, width - wall).turn(rx=90).move(z=height * 3 / 16)
    s3d.hole(rail, hole_d, depth=wall, on=frames)
    return rail


def clevis_pin(name, shaft_d=12.7, shaft_l=55.88, head_d=16, head_l=4.07, bore_d=3.97):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, rx=90, y=1.4)
    head = s3d.extrude("head", s3d.circle(head_d), head_l, both=True)
    head = s3d.at(head, rx=90, y=-28.575)
    tip = s3d.cone("tip", shaft_d, 2.54, d2=10.16)
    tip = s3d.at(tip, rx=-90, y=28.07)
    pin = s3d.join(shaft, head, tip)
    bore_frame = s3d.Frame((0, 26.24, 0), normal=(1, 0, 0))
    s3d.hole(pin, bore_d, on=bore_frame, depth=12.7)
    return pin


def washer(name):
    ob = s3d.extrude(name, s3d.circle(25.4), 4.76, both=True)
    s3d.hole(ob, 12.7)
    return s3d.at(ob, rx=90)


def cam_follower(name, bore_d=12.7, shaft_d=44.45, length=25.4):
    body = s3d.extrude(name, s3d.circle(shaft_d), length, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 1.27, edges="top bottom")
    body = s3d.at(body, rx=90)
    return body
