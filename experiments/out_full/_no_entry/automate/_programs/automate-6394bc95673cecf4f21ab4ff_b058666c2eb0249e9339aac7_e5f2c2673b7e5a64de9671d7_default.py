import math
import sand3d as s3d


def linkage_mechanism():
    base_pivot = base_pivot_body()
    crank_carrier = carrier(base_pivot, "crank_carrier", x=-64.78, y=-0.03, z=8.16, rx=-90)
    arm_pivot = pivot(crank_carrier, "arm_pivot", x=42.09, y=-7.5)
    clevis_carrier = spinning_carrier(arm_pivot, "clevis_carrier", z=-15, rx=-180, rz=-180)
    clevis_pivot = pivot_pin(clevis_carrier, "clevis_pivot", y=-59.75)
    link_carrier = spinning_carrier_(clevis_pivot, "link_carrier", z=-15, rz=-180)
    link_pivot = pivot_pin(link_carrier, "link_pivot", x=49.15, y=-12.5, z=15)
    return s3d.assembly(
        "linkage_mechanism",
        base_pivot,
        crank_carrier,
        arm_pivot,
        clevis_carrier,
        clevis_pivot,
        link_carrier,
        link_pivot,
    )


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(crank_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(arm_pivot_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(clevis_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pivot_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pivot_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_carrier_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(link_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def base_pivot_body():
    piece = s3d.transform(small_pivot_pin("small_pivot_pin_1"), x=-64.78, y=-0.03, z=8.16)
    return s3d.group("base_pivot", piece)


def crank_carrier_body(name):
    piece = s3d.transform(crank_arm(f"{name}_piece"), y=-3.44, rx=90)
    return s3d.group(name, piece)


def arm_pivot_body(name):
    piece = s3d.transform(small_pivot_pin(f"{name}_piece"), rx=90)
    return s3d.group(name, piece)


def clevis_carrier_body(name):
    piece = s3d.transform(forked_clevis(f"{name}_piece"), y=-32.27, z=-15, rx=90)
    return s3d.group(name, piece)


def pivot_body(name):
    piece = s3d.transform(large_pivot_pin(f"{name}_piece"), z=-15, rx=90)
    return s3d.group(name, piece)


def link_carrier_body(name):
    piece = s3d.transform(connecting_link(f"{name}_piece"), x=61.99, y=-6.25, rx=-90)
    return s3d.group(name, piece)


def crank_arm(
    name,
    length=100,
    width=25,
    height=23.12,
    bar_h=15,
    end_length=20,
    end_width=20,
    bore_d=10,
    boss_d=15,
    boss_length=21,
    edge_r=2,
):
    top = height / 2
    bottom = top - bar_h
    arm = s3d.at(
        s3d.extrude(name, s3d.rect(length - end_length, width), bar_h, both=True), x=-end_length / 2, z=top - bar_h / 2
    )
    end = s3d.at(
        s3d.extrude("end", s3d.rect(end_length, end_width), bar_h, both=True),
        x=(length - end_length) / 2,
        z=top - bar_h / 2,
    )
    arm = s3d.join(arm, end)
    s3d.fillet(arm, edge_r)
    boss = pivot_boss(boss_d, boss_length, bottom, edge_r)
    arm = s3d.join(arm, boss)
    pivot_holes(arm, bore_d, bottom, length, top, bar_h)
    return arm


def pivot_boss(d, length, z, radius):
    boss = s3d.at(s3d.extrude("pivot", s3d.circle(d), length, both=True), rx=90, z=z)
    return s3d.fillet(boss, radius)


def pivot_holes(arm, diameter, bottom, length, top, bar_h):
    s3d.hole(arm, diameter, on=s3d.Frame((0, 0, bottom), normal=(0, 1, 0)))
    s3d.hole(arm, diameter, on=s3d.Frame((42.09, 0, top - bar_h / 2), normal=(0, 1, 0)))
    s3d.hole(arm, diameter, on=s3d.Frame((-41.13, 0, 0)))


def connecting_link(
    name,
    length=150,
    width=25,
    height=25,
    end_x=75.51,
    shoulder_x=-44.49,
    left_eye_x=-61.99,
    lower_eye_x=-12.83,
    bore_d=20,
    edge_r=1,
    eye_width=20,
):
    bottom = -height / 4
    eye_z = height / 4
    bar_length = end_x - shoulder_x
    body = s3d.at(
        s3d.extrude(name, s3d.rect(bar_length, width), height, both=True), x=(end_x + shoulder_x) / 2, z=eye_z
    )
    pad = s3d.at(
        s3d.extrude("eye_pad", s3d.rect(shoulder_x - left_eye_x, eye_width), height, both=True),
        x=(shoulder_x + left_eye_x) / 2,
        z=eye_z,
    )
    end_eye = s3d.at(s3d.extrude("end_eye", s3d.circle(height), eye_width, both=True), x=left_eye_x, z=eye_z, rx=90)
    lower_eye = s3d.at(s3d.extrude("lower_eye", s3d.circle(height), width, both=True), x=lower_eye_x, z=bottom, rx=90)
    body = s3d.join(body, pad, end_eye, lower_eye)
    body = round_link(body, edge_r)
    body = bore_eye(body, bore_d, left_eye_x, eye_z)
    body = bore_eye(body, bore_d, lower_eye_x, bottom)
    return body


def round_link(body, radius):
    return s3d.fillet(body, radius)


def bore_eye(body, diameter, x, z):
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, z), (0, 1, 0)))


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def small_pivot_pin(name):
    return rod(name, 10, 30)


def large_pivot_pin(name):
    return rod(name, 20, 30)


def forked_clevis(
    name,
    w=25,
    d=25,
    h=80,
    stem=15,
    thickness=2.5,
    top_corner=6,
    upper_hole=20,
    lower_hole=10,
    upper_z=27.47,
    lower_z=-32.27,
    web_top=11.21,
    web_bottom=-22.82,
    shoulder_z=2.44,
    waist_z=-8.74,
):
    outline = clevis_outline(w, h, stem, top_corner, shoulder_z, waist_z, lower_z)
    cheek = s3d.extrude(name, outline, thickness, both=True)
    cheek = s3d.at(cheek, rx=90, y=(d - thickness) / 2)
    opposite = s3d.transform(s3d.copy(cheek), mirror="y")
    web = s3d.at(s3d.extrude("web", outline, d - 2 * thickness, both=True), rx=90)
    limit = s3d.at(
        s3d.extrude("web_limits", s3d.rect(w, d), web_top - web_bottom, both=True), z=(web_top + web_bottom) / 2
    )
    web = s3d.intersect(web, limit)
    part = s3d.join(cheek, opposite, web)
    part = pin_bore(part, upper_hole, upper_z)
    part = pin_bore(part, lower_hole, lower_z)
    return part


def clevis_outline(w, h, stem, corner, shoulder_z, waist_z, lower_z):
    shoulder = (w - stem) / 2
    relief = 2 * shoulder
    angle = math.degrees(math.atan2(waist_z - shoulder_z, 2 * shoulder))
    return s3d.poly(
        [
            (-w / 2 + corner, h / 2),
            (w / 2 - corner, h / 2),
            s3d.arc((w / 2 - corner, h / 2 - corner), corner, 90, 0),
            (w / 2, shoulder_z),
            s3d.arc((stem / 2, shoulder_z), shoulder, 0, angle),
            s3d.arc((stem / 2 + relief, waist_z), relief, angle + 180, 180),
            (stem / 2, lower_z),
            s3d.arc((0, lower_z), stem / 2, 0, -180),
            (-stem / 2, waist_z),
            s3d.arc((-stem / 2 - relief, waist_z), relief, 0, -angle),
            s3d.arc((-stem / 2, shoulder_z), shoulder, 180 - angle, 180),
            (-w / 2, h / 2 - corner),
            s3d.arc((-w / 2 + corner, h / 2 - corner), corner, 180, 90),
        ]
    )


def pin_bore(part, diameter, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
