import math
import sand3d as s3d


def drill_press():
    base_support = base_support_body()
    turntable = spinning_turntable(base_support, "turntable", x=0.19, y=68.09, z=18.97)
    upright_carriage = upright_support(turntable, "upright_carriage", z=6, rz=-151.53)
    crank = spinning_crank(upright_carriage, "crank", x=-2.64, y=1.43, z=199.27, rx=90, ry=-5.86, rz=61.53)
    pivot = spinning_pivot(crank, "pivot", x=190.27, z=-3, ry=-90)
    left_linkage = short_link(pivot, "left_linkage", z=-15, rz=-180)
    right_linkage = long_link(left_linkage, "right_linkage", z=-5, rz=-145.14)
    return s3d.assembly(
        "drill_press", base_support, turntable, upright_carriage, crank, pivot, left_linkage, right_linkage
    )


def spinning_turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turntable = s3d.at(turntable_body(name), on=frame)
    s3d.joint(f"{name}_spin", turntable, frame, kind="continuous")
    return turntable


def upright_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upright_carriage = s3d.at(upright_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", upright_carriage, frame, kind="continuous")
    return upright_carriage


def spinning_crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank = s3d.at(crank_body(name), on=frame)
    s3d.joint(f"{name}_spin", crank, frame, kind="continuous")
    return crank


def spinning_pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot = s3d.at(pivot_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivot, frame, kind="continuous")
    return pivot


def short_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_linkage = s3d.at(left_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", left_linkage, frame, kind="continuous")
    return left_linkage


def long_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_linkage = s3d.at(right_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", right_linkage, frame, kind="continuous")
    return right_linkage


def base_support_body():
    piece = s3d.transform(hub_wheel("base_support_piece"), x=0.19, y=68.09, z=12.47, rx=90)
    return s3d.group("base_support", piece)


def turntable_body(name):
    piece = s3d.transform(base_disk(f"{name}_piece"), x=0, y=0, z=3, rx=90, rz=-151.53)
    return s3d.group(name, piece)


def upright_carriage_body(name):
    piece = s3d.transform(upright_link(f"{name}_piece"), x=0, y=0, z=105, rz=-28.47)
    return s3d.group(name, piece)


def crank_body(name):
    piece = s3d.transform(crank_arm(f"{name}_piece"), x=90.27, y=-6, z=-3)
    return s3d.group(name, piece)


def pivot_body(name):
    piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=-7.5)
    return s3d.group(name, piece)


def left_linkage_body(name):
    piece = s3d.transform(left_link(f"{name}_piece"), x=12.55, y=-8.37, z=-2.5, rx=-90)
    return s3d.group(name, piece)


def right_linkage_body(name):
    piece = s3d.transform(right_link(f"{name}_piece"), x=19.81, y=17.6, z=2.5, rx=90)
    return s3d.group(name, piece)


def upright_link(name, w=6, d=20, h=210, bore_d=5, bore_z=94.27):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=w / 2), d, both=True), rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(1, 0, 0)))
    return plate


def hub_wheel(name):
    ob = s3d.extrude(name, s3d.circle(35.0), 25.0, both=True)
    s3d.hole(ob, 2.5)
    return s3d.at(ob, rx=90)


def base_disk(name, diameter=120, thickness=6, bore=2.5, slot_width=20, slot_height=6, slot_z=31, recess=1):
    disk = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(disk, bore)
    slot = s3d.at(s3d.box("recess", slot_width, slot_height, recess), y=slot_z, z=thickness / 2 - recess / 2)
    s3d.cut(disk, slot)
    return s3d.at(disk, rx=90)


def right_link(
    name,
    width=143.75,
    thickness=5,
    height=161.24,
    tab_width=40,
    tab_height=15,
    web=10,
    slope=47,
    small_bore=2,
    large_bore=3.12,
):
    half = width / 2
    half_h = height / 2
    shoulder = half_h - tab_height
    angle = math.radians(slope)
    end_x = half - web * math.sin(angle)
    end_z = -half_h + web * math.cos(angle)
    inside_x = half + (end_z - shoulder) / math.tan(angle)
    outline = [
        (-half, half_h),
        (-half + tab_width, half_h),
        (-half + tab_width, shoulder),
        (inside_x, shoulder),
        (half, end_z),
        (end_x, -half_h),
        (-half, shoulder),
    ]
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    plate = link_bore(plate, small_bore, 29.01, -34.73)
    return link_bore(plate, large_bore, -19.81, 17.6)


def link_bore(part, diameter, x, z):
    return s3d.hole(part, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.0), 15.0, both=True))


def crank_arm(name, length=200, width=32, thickness=6):
    plate_width = width - 12
    plate_y = width / 2 - plate_width / 2
    arm = s3d.at(s3d.extrude(name, s3d.rect(length, plate_width, r=5), thickness), y=plate_y, z=-3)
    s3d.hole(arm, 5, on=[(-90.27, 6)])
    pin = s3d.extrude("pin", s3d.circle(10), thickness, both=True)
    pin_a = s3d.at(s3d.copy(pin), x=-95, y=1)
    pin_b = s3d.at(pin, x=-95, y=11)
    cross_pin = s3d.at(s3d.extrude("cross_pin", s3d.circle(6), 12, both=True), x=-35, y=-10, rx=90)
    s3d.join(arm, pin_a, pin_b, cross_pin)
    return arm


def left_link(name, w=129.86, t=5, h=143.25, head_w=40, head_h=40, lip=15, tip_rise=6.25, tip_run=10.6):
    x = w / 2
    z = h / 2
    shoulder = z - head_h
    inner = -x + lip
    foot = x - tip_run
    slope = (h - lip - tip_rise) / (w - lip)
    lower_start = foot - (shoulder + z) / slope
    outline = s3d.poly(
        [
            (-x, shoulder),
            (lower_start, shoulder),
            (foot, -z),
            (x, -z + tip_rise),
            (inner, z - lip),
            (-x + head_w, z - lip),
            (-x + head_w, z),
            (-x, z),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    return link_bores(plate, small_d=2, large_d=2.73, small_x=32.22, small_z=-40.13, large_x=-12.55, large_z=8.37)


def link_bores(plate, *, small_d, large_d, small_x, small_z, large_x, large_z):
    s3d.hole(plate, small_d, on=s3d.Frame((small_x, 0, small_z), normal=(0, 1, 0)))
    s3d.hole(plate, large_d, on=s3d.Frame((large_x, 0, large_z), normal=(0, 1, 0)))
    return plate
