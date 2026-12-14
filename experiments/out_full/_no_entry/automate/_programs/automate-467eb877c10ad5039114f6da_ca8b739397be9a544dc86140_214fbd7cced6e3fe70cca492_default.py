import math
import sand3d as s3d


def roller_support_stand():
    pohjalevy = pohjalevy_body()
    plain_washer_mount = washer(pohjalevy, "plain_washer_mount", x=-9, y=-0.03, z=41.99, rx=90, ry=24.2, rz=90)
    slotted_washer_mount = spinning_mount(
        pohjalevy, "slotted_washer_mount", x=9, y=-0.03, z=41.99, rx=90, ry=-47.6, rz=-90
    )
    roller_carriage = roller(pohjalevy, "roller_carriage", x=5, y=-0.03, z=41.99, rx=-90, ry=-4.57, rz=-90)
    axle_bolt_carriage = bolt(plain_washer_mount, "axle_bolt_carriage", z=-1)
    lock_nut_carriage = locknut(slotted_washer_mount, "lock_nut_carriage", z=-1)
    spacer_carriage = spacer(roller_carriage, "spacer_carriage", rz=4.44)
    return s3d.assembly(
        "roller_support_stand",
        pohjalevy,
        plain_washer_mount,
        slotted_washer_mount,
        roller_carriage,
        axle_bolt_carriage,
        lock_nut_carriage,
        spacer_carriage,
    )


def washer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plain_washer_mount = s3d.at(plain_washer_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", plain_washer_mount, frame, kind="continuous")
    return plain_washer_mount


def spinning_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slotted_washer_mount = s3d.at(slotted_washer_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", slotted_washer_mount, frame, kind="continuous")
    return slotted_washer_mount


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller_carriage = s3d.at(roller_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", roller_carriage, frame, kind="continuous")
    return roller_carriage


def bolt(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle_bolt_carriage = s3d.at(axle_bolt_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", axle_bolt_carriage, frame, kind="prismatic", range=(-3.8, 3.8))
    return axle_bolt_carriage


def locknut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lock_nut_carriage = s3d.at(lock_nut_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", lock_nut_carriage, frame, kind="continuous")
    return lock_nut_carriage


def spacer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer_carriage = s3d.at(spacer_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", spacer_carriage, frame, kind="continuous")
    return spacer_carriage


def pohjalevy_body():
    one = s3d.transform(roller_support_plate("roller_support_plate_1"), x=-7, y=-0.03, z=26.99)
    two = s3d.transform(roller_support_plate("roller_support_plate_2"), x=7, y=-0.03, z=26.99)
    base = s3d.transform(base_plate("base_plate"), x=0, y=-0.03, z=1.99)
    return s3d.group("pohjalevy_body", one, two, base)


def plain_washer_mount_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=17, length=1, bore=10), z=-0.5, ry=90)
    return s3d.group(name, piece)


def slotted_washer_mount_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=17, length=1, bore=10), z=-0.5, ry=90)
    return s3d.group(name, piece)


def roller_carriage_body(name):
    piece = s3d.transform(support_roller(f"{name}_piece"), z=-5, ry=90)
    return s3d.group(name, piece)


def axle_bolt_carriage_body(name):
    piece = s3d.transform(axle_bolt(f"{name}_piece"), x=-0.13, z=11.5, ry=-90, rz=180)
    return s3d.group(name, piece)


def lock_nut_carriage_body(name):
    piece = s3d.transform(m10_lock_nut(f"{name}_piece"), y=-0.02, z=-5, ry=90, rz=90)
    return s3d.group(name, piece)


def spacer_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=18, length=10, bore=10), z=-5, ry=90)
    return s3d.group(name, piece)


def roller_support_plate(name, thickness=4, width=30, height=50, bore_d=10):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    bore_frame = s3d.Frame((0, 0, height * 0.3), normal=(1, 0, 0))
    plate = s3d.hole(plate, bore_d, depth=thickness, on=bore_frame)
    rebate = s3d.extrude("bottom_rebate", s3d.rect(thickness + 2, 2), 2, both=True)
    left = s3d.at(s3d.copy(rebate), y=-width / 2 + 1, z=-height / 2 + 1)
    right = s3d.at(rebate, y=width / 2 - 1, z=-height / 2 + 1)
    plate = s3d.cut(plate, left, right)
    return plate


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def axle_bolt(name, shaft_d=10, shaft_l=29, head_d=19.99, head_l=7, pitch=1.25, tip_d=8, tip_l=1, axis_z=0.13):
    shoulder = (head_l - shaft_l - tip_l) / 2
    head = s3d.extrude(name, s3d.polygon(6, head_d), head_l, both=True)
    head = s3d.at(head, rz=90)
    head = s3d.transform(head, ry=90, x=shoulder - head_l / 2, z=axis_z)
    shaft = s3d.thread("thread", shaft_d, shaft_l, pitch)
    shaft = s3d.at(shaft, ry=90, x=shoulder, z=axis_z)
    tip = s3d.cone("tip", shaft_d, tip_l, d2=tip_d)
    tip = s3d.at(tip, ry=90, x=shoulder + shaft_l, z=axis_z)
    return s3d.join(head, shaft, tip)


def base_plate(
    name, width=110, depth=110, thickness=4, bore_d=14, pitch_radius=45.25, slot_width=4, slot_length=26, slot_pitch=12
):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, depth=thickness, on=s3d.ring(4, pitch_radius, start=45))
    s3d.pocket(
        plate, s3d.rect(slot_width, slot_length), depth=thickness, on=s3d.grid(2, 1, slot_pitch).move(z=thickness / 2)
    )
    return plate


def m10_lock_nut(name, length=10, across_flats=17, bore_d=8.75, collar_r=2, mouth_d=12, thread_d=10, pitch=1.25):
    radius = across_flats / math.sqrt(3)
    half = length / 2
    shoulder = half - collar_r
    bevel = (radius - across_flats / 2) / math.tan(math.radians(60))
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, radius * 2), length - collar_r), z=-half)
    envelope = s3d.revolve(
        "end_chamfers",
        s3d.poly(
            [
                (0, -half),
                (across_flats / 2, -half),
                (radius, -half + bevel),
                (radius, shoulder - bevel),
                (across_flats / 2, shoulder),
                (0, shoulder),
            ]
        ),
    )
    body = s3d.intersect(body, envelope)
    body = s3d.join(body, rounded_collar(across_flats / 2, collar_r, shoulder))
    body = s3d.hole(body, bore_d)
    body = internal_thread(body, thread_d, length, pitch)
    body = mouth_chamfers(body, mouth_d, bore_d, half)
    body = s3d.transform(body, rz=90)
    return s3d.transform(body, ry=90)


def rounded_collar(radius, fillet_r, shoulder):
    profile = s3d.poly(
        [
            (0, shoulder),
            (radius, shoulder),
            s3d.arc(center=(radius - fillet_r, shoulder), r=fillet_r, start=0, end=90),
            (0, shoulder + fillet_r),
        ]
    )
    return s3d.revolve("locking_collar", profile)


def internal_thread(body, diameter, length, pitch):
    tool = s3d.at(s3d.thread("thread_tool", diameter, length, pitch), z=-length / 2, rz=180)
    return s3d.cut(body, tool)


def mouth_chamfers(body, mouth_d, bore_d, half):
    body = s3d.hole(body, bore_d, on=s3d.Frame((0, 0, half)), csk=(mouth_d, 90))
    return s3d.hole(body, bore_d, on=s3d.Frame((0, 0, -half), normal=(0, 0, -1)), csk=(mouth_d, 90))


def support_roller(name, width=10, diameter=40, bore_d=18, pitch=7.5):
    rim_width = pitch / 3
    band = width - 2 * rim_width
    core_d = diameter - 2 * rim_width
    roller = s3d.at(s3d.extrude(name, s3d.circle(core_d), band, both=True), ry=90)
    rim = s3d.at(s3d.extrude("rim", s3d.circle(diameter), rim_width, both=True), ry=90)
    left = s3d.at(s3d.copy(rim), x=-pitch / 2)
    right = s3d.at(rim, x=pitch / 2)
    s3d.join(roller, left, right)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), width, both=True), ry=90)
    s3d.cut(roller, bore)
    return roller
