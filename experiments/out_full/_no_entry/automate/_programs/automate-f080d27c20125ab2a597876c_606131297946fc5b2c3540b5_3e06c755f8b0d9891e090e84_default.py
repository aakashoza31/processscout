import math
import sand3d as s3d


def linear_actuator():
    drive_mount = drive_mount_body()
    sliding_carriage = carriage(drive_mount, "sliding_carriage", x=128.27, y=0.01, z=6.35, ry=-90)
    short_tube_carriage = short_tube(sliding_carriage, "short_tube_carriage", z=-6.89)
    long_tube_carriage = long_tube(sliding_carriage, "long_tube_carriage", z=216.69)
    return s3d.assembly("linear_actuator", drive_mount, sliding_carriage, short_tube_carriage, long_tube_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(0, 5))
    return sliding_carriage


def short_tube(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    short_tube_carriage = s3d.at(short_tube_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", short_tube_carriage, frame, kind="prismatic", range=(0, 46.7))
    return short_tube_carriage


def long_tube(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    long_tube_carriage = s3d.at(long_tube_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", long_tube_carriage, frame, kind="prismatic", range=(-105.1, 0))
    return long_tube_carriage


def drive_mount_body():
    bracket = s3d.transform(mounting_bracket("drive_mount_mounting_bracket"), x=116.82, y=0.01, z=6.35)
    screw = s3d.transform(lead_screw("drive_mount_lead_screw"), x=129.19, y=0.01, z=6.35)
    return s3d.group("drive_mount", bracket, screw)


def sliding_carriage_body(name):
    piece = s3d.transform(sliding_collar(f"{name}_piece"), z=-0.39, ry=90)
    return s3d.group(name, piece)


def short_tube_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=12.7, length=50, bore=11.99), z=-52.67, ry=90)
    return s3d.group(name, piece)


def long_tube_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=12.7, length=249, bore=11.99), ry=90)
    return s3d.group(name, piece)


def mounting_bracket(
    name,
    length=11.43,
    width=6.35,
    height=6.35,
    flange_t=1.14,
    sleeve_d=3.63,
    bore_d=2.18,
    rail_t=1.02,
    lip=0.127,
    pin_d=0.97,
):
    rear = -1.78
    front = rear + flange_t
    end = length / 2
    inner_end = 5.37
    bore_depth = 3.43
    part = s3d.at(s3d.extrude(name, s3d.rect(width, height), flange_t), x=rear, ry=90)
    part = add_rails(part, rear, length, width, height, rail_t, lip)
    pin = axial_cylinder("rear contact", pin_d, length / 2 + rear, -length / 2)
    sleeve = axial_cylinder("outer sleeve", sleeve_d, end - front - lip * 2, front)
    tip = s3d.at(s3d.cone("nose", sleeve_d, lip * 2, d2=sleeve_d - lip * 2), x=end - lip * 2, ry=90)
    sleeve = s3d.join(sleeve, tip)
    sleeve = s3d.hole(sleeve, 3.05, depth=3.1, on=s3d.Frame((end, 0, 0), normal=(1, 0, 0)))
    inner = axial_cylinder("inner sleeve", 3, inner_end - front, front)
    bevel = s3d.at(s3d.cone("inner bevel", 3, lip, d2=3 - lip * 2), x=inner_end, ry=90)
    sleeve = s3d.join(sleeve, inner, bevel)
    sleeve = s3d.hole(sleeve, bore_d, depth=bore_depth, on=s3d.Frame((inner_end + lip, 0, 0), normal=(1, 0, 0)))
    contact_d = 0.51
    contact_start = 2.285
    contact_length = 2.03
    floor = inner_end + lip - bore_depth
    shoulder = axial_cylinder("contact shoulder", pin_d, contact_start - floor + lip, floor - lip)
    contact = axial_cylinder("contact", contact_d, contact_length, contact_start)
    contact_tip = s3d.at(
        s3d.cone("contact tip", contact_d, contact_d, d2=contact_d / 2), x=contact_start + contact_length, ry=90
    )
    return s3d.join(part, pin, sleeve, shoulder, contact, contact_tip)


def axial_cylinder(name, diameter, length, start):
    return s3d.at(s3d.cylinder(name, diameter, length), x=start, ry=90)


def add_rails(part, rear, length, width, height, thickness, lip):
    rail_length = length / 2 + rear
    frames = s3d.grid(
        2, 2, width - 2 * lip - thickness, height - 2 * lip - thickness, on=s3d.Frame((rear, 0, 0), normal=(-1, 0, 0))
    )
    rails = s3d.at(s3d.box("rails", thickness, thickness, rail_length), on=frames)
    return s3d.join(part, rails)


def lead_screw(
    name,
    length=17.45,
    diameter=4.73,
    rear_d=6.3,
    collar_d=7.75,
    shoulder=-1.97,
    collar_x=-0.44,
    collar_t=0.46,
    nut_end=1.87,
    tip_d=1.57,
    tip_l=2.51,
):
    end = length / 2
    rear_end = -end
    tip_start = end - tip_l
    neck_start = 5.175
    neck_end = 5.705
    main = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, rear_end),
                (rear_d / 2, rear_end),
                (rear_d / 2, shoulder),
                (diameter / 2, shoulder),
                (diameter / 2, 4.74),
                (3.86 / 2, neck_start),
                (3.07 / 2, neck_start),
                (3.07 / 2, neck_end),
                (2.06 / 2, tip_start),
                (tip_d / 2, tip_start),
                (tip_d / 2, end),
                (0, end),
            ]
        ),
    )
    main = s3d.at(main, ry=90)
    collar = axial_prism("collar", s3d.circle(collar_d), collar_x - collar_t / 2, collar_x + collar_t / 2)
    rear_nut = wrench_nut("rear_nut", rear_d, shoulder, -1.18)
    front_nut = wrench_nut("front_nut", rear_d, 0.2, nut_end)
    main = s3d.join(main, collar, rear_nut, front_nut)
    main = rear_recess(main, rear_end, 3.73, 4.625, 5.31, 0.15)
    pin = axial_prism("inner_pin", s3d.circle(2.01), -6.875, -4.1)
    main = s3d.join(main, pin)
    main = s3d.hole(main, 0.89, on=s3d.Frame((end, 0, 0), normal=(1, 0, 0)), depth=2.03)
    tool = s3d.at(
        s3d.extrude("flat", s3d.rect(neck_start - nut_end, rear_d), rear_d, both=True),
        x=(neck_start + nut_end) / 2,
        y=1.95 + rear_d / 2,
    )
    main = s3d.cut(main, tool)
    return main


def axial_prism(name, profile, start, end):
    return s3d.at(s3d.extrude(name, profile, end - start, both=True), ry=90, x=(start + end) / 2)


def wrench_nut(name, flats, start, end):
    ob = axial_prism(name, s3d.polygon(6, flats * 2 / (3**0.5)), start, end)
    return s3d.transform(ob, rx=30)


def rear_recess(ob, end, diameter, depth, entry_d, entry_depth):
    return s3d.hole(
        ob, diameter, on=s3d.Frame((end, 0, 0), normal=(-1, 0, 0)), depth=depth, cbore=(entry_d, entry_depth)
    )


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def sliding_collar(
    name, length=25, outer_d=11.8, collar_d=12.7, inner_left=10.24, inner_right=10.43, inner_center=5.68
):
    body = s3d.at(s3d.cylinder(name, outer_d, length), ry=90, x=-length / 2)
    ring = s3d.at(s3d.cylinder("collar", collar_d, 1), ry=90, x=-0.5)
    s3d.join(body, ring)
    left_bore = s3d.at(s3d.cylinder("left_bore", inner_left, 12), ry=90, x=-12.5)
    right_bore = s3d.at(s3d.cylinder("right_bore", inner_right, 12), ry=90, x=0.5)
    center_bore = s3d.at(s3d.cylinder("center_bore", inner_center, 1), ry=90, x=-0.5)
    s3d.cut(body, left_bore, right_bore, center_bore)
    return body
