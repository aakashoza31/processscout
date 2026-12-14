import sand3d as s3d


def articulated_support_stand():
    upper_arm = upper_arm_body()
    handle = spinning_handle(upper_arm, "handle", x=-6.19, y=-0.63, z=326.95, rx=90, ry=-5, rz=-90)
    lower_arm = arm(upper_arm, "lower_arm", x=-6.19, y=161.72, z=164.6, rx=90, ry=45, rz=-90)
    base = foot(lower_arm, "base", x=228.73, y=20.01, rz=95)
    return s3d.assembly("articulated_support_stand", upper_arm, handle, lower_arm, base)


def spinning_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle = s3d.at(handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", handle, frame, kind="continuous")
    return handle


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_arm = s3d.at(lower_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", lower_arm, frame, kind="continuous")
    return lower_arm


def foot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    base = s3d.at(base_body(name), on=frame)
    s3d.joint(f"{name}_spin", base, frame, kind="continuous")
    return base


def upper_arm_body():
    red_hinge_bracket_1 = s3d.transform(red_hinge_bracket("red_hinge_bracket_1"), x=0.04, y=5.55, z=320.77, rx=45)
    support_tube_2 = s3d.transform(support_tube("support_tube_2"), x=0.04, y=80.54, z=245.78, rx=45)
    red_hinge_bracket_2 = s3d.transform(red_hinge_bracket("red_hinge_bracket_2"), x=0.04, y=155.53, z=170.78, rx=-135)
    return s3d.group("upper_arm", red_hinge_bracket_1, support_tube_2, red_hinge_bracket_2)


def handle_body(name):
    piece = s3d.transform(slotted_handle(f"{name}_piece"), x=80, y=-0.12, z=-6.23, ry=90, rz=-90)
    return s3d.group(name, piece)


def lower_arm_body(name):
    green_hinge_bracket_1 = s3d.transform(
        green_hinge_bracket(f"{name}_green_hinge_bracket_1"), x=8.72, y=0.76, z=-6.23, ry=90, rz=-175
    )
    support_piece = s3d.transform(support_tube(f"{name}_support_tube"), x=114.36, y=10.01, z=-6.23, ry=90, rz=5)
    green_hinge_bracket_2 = s3d.transform(
        green_hinge_bracket(f"{name}_green_hinge_bracket_2"), x=220.01, y=19.25, z=-6.23, ry=90, rz=5
    )
    return s3d.group(name, green_hinge_bracket_1, support_piece, green_hinge_bracket_2)


def base_body(name):
    piece = s3d.transform(base_plate(f"{name}_piece"), x=-4.98, y=-4.17, z=-6.23, ry=90, rz=40)
    return s3d.group(name, piece)


def base_plate(name, d=115.53, t=4, boss_d=20, boss_h=16.98):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    plate = s3d.at(plate, z=-8.51)
    plate = s3d.chamfer(plate, 1.8, edges="top bottom")
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=-6.51)
    s3d.join(plate, boss)
    slot = s3d.at(s3d.box("slot", boss_d, 10, boss_h / 2), z=10.47 - boss_h / 4)
    s3d.cut(plate, slot)
    return plate


def slotted_handle(name, width=29, length=180, height=20, rail=1.96, lug_width=12.45, bore_d=3.5, shoulder=3.78):
    top = height / 2
    bottom = -top
    start = -length / 2 + height
    end = length / 2
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-width / 2, start - shoulder),
                (width / 2, start - shoulder),
                (width / 2, end - 5),
                (width / 2 - 5, end),
                (-width / 2 + 5, end),
                (-width / 2, end - 5),
            ]
        ),
        height,
        both=True,
    )
    body = channel(body, width, rail, start, end - 5, top)
    ramp = s3d.extrude("end slope", s3d.poly([(end - 25, bottom), (end, bottom), (end, 1.5)]), width + 2, both=True)
    ramp = s3d.at(ramp, rx=90, rz=90)
    s3d.cut(body, ramp)
    lug = lug_feature(lug_width, height, bore_d, -length / 2 + height / 2)
    return s3d.join(body, lug)


def channel(body, width, rail, start, end, top):
    inner = width / 2 - rail
    valley = inner - 3
    profile = s3d.poly(
        [
            (-inner, top + 1),
            (inner, top + 1),
            (inner, top - 1),
            (valley, top - 6.5),
            (0, top - 1),
            (-valley, top - 6.5),
            (-inner, top - 1),
        ]
    )
    tool = s3d.extrude("twin grooves", profile, end - start, both=True)
    tool = s3d.at(tool, rx=90, y=(start + end) / 2)
    return s3d.cut(body, tool)


def lug_feature(width, diameter, bore_d, y):
    lug = s3d.extrude("lug", s3d.circle(diameter), width, both=True)
    lug = s3d.at(lug, ry=90, y=y)
    outline = s3d.poly(
        [
            (y - diameter / 2, -diameter / 2),
            (y + diameter / 2, -diameter / 2),
            (y + diameter / 2, -3),
            (y + 8, -3),
            (y, 4),
            (y - diameter / 2, 0),
        ]
    )
    clip = s3d.extrude("lug outline", outline, width + 2, both=True)
    clip = s3d.at(clip, rx=90, rz=90)
    s3d.intersect(lug, clip)
    return s3d.hole(lug, bore_d, on=s3d.Frame((width / 2, y, 0), normal=(1, 0, 0)))


def red_hinge_bracket(
    name,
    diameter=20,
    height=25.51,
    foot_d=16.5,
    foot_h=6.7,
    gap=12.46,
    floor_z=-2.36,
    crown_z=2.74,
    bore_d=11.55,
    pin_d=3.5,
    pin_z=8.74,
):
    bottom = -height / 2
    shoulder = bottom + foot_h
    taper_h = (diameter - foot_d) / 2
    part = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (foot_d / 2, bottom),
                (foot_d / 2, shoulder),
                (diameter / 2, shoulder + taper_h),
                (diameter / 2, height / 2),
                (0, height / 2),
            ]
        ),
    )
    part = round_crown(part, diameter, height, crown_z)
    part = fork_slot(part, gap, diameter, height, floor_z)
    part = s3d.hole(part, bore_d, on=s3d.Frame((0, 0, bottom), (0, 0, -1)), depth=floor_z - bottom)
    part = s3d.hole(part, pin_d, on=s3d.Frame((-diameter / 2, 0, pin_z), (-1, 0, 0)))
    return part


def round_crown(part, diameter, height, crown_z):
    crown = s3d.extrude("crown_limit", s3d.circle(diameter), diameter, both=True)
    crown = s3d.at(crown, ry=90, z=crown_z)
    lower = s3d.at(s3d.box("lower_limit", diameter, diameter, height / 2 + crown_z), z=-height / 2)
    return s3d.intersect(part, s3d.join(lower, crown))


def fork_slot(part, gap, diameter, height, floor_z):
    tool = s3d.at(s3d.box("fork_slot", gap, diameter, height), z=floor_z)
    return s3d.cut(part, tool)


def green_hinge_bracket(
    name,
    diameter=20,
    height=25.5,
    stem_d=16.5,
    bore_d=8.95,
    lug_width=12.45,
    stem_h=6.7,
    ledge_z=-1.25,
    roof_z=2.75,
    cross_d=3.5,
    cross_z=8.75,
):
    bottom = -height / 2
    shoulder_h = (diameter - stem_d) / 2
    shoulder_z = bottom + stem_h
    ledge_bottom = shoulder_z + shoulder_h
    base = s3d.at(s3d.cylinder(name, stem_d, stem_h), z=bottom)
    shoulder = s3d.at(s3d.cone("shoulder", stem_d, shoulder_h, d2=diameter), z=shoulder_z)
    collar = s3d.at(s3d.cylinder("collar", diameter, ledge_z - ledge_bottom), z=ledge_bottom)
    crown = crown_feature(lug_width, diameter, ledge_z, roof_z)
    part = s3d.join(base, shoulder, collar, crown)
    s3d.hole(part, bore_d)
    cross_bore(part, cross_d, cross_z, lug_width)
    return part


def crown_feature(width, diameter, bottom, centre):
    radius = diameter / 2
    outline = s3d.poly(
        [(-radius, bottom), (radius, bottom), (radius, centre), s3d.arc(center=(0, centre), r=radius, start=0, end=180)]
    )
    crown = s3d.extrude("crown", outline, width, both=True)
    crown = s3d.at(crown, rx=90, rz=90)
    envelope = s3d.at(s3d.cylinder("envelope", diameter, centre + radius - bottom), z=bottom)
    return s3d.intersect(crown, envelope)


def cross_bore(part, diameter, z, width):
    s3d.hole(part, diameter, on=s3d.Frame((width / 2, 0, z), normal=(1, 0, 0)))


def support_tube(name):
    ob = s3d.extrude(name, s3d.circle(20.0), 200.0, both=True)
    s3d.hole(ob, 16.84)
    return s3d.at(ob)
