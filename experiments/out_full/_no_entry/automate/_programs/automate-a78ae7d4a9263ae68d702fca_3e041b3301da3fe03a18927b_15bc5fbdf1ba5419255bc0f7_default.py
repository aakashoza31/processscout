import math
import sand3d as s3d


def pivoting_crank():
    pivot_base = pivot_base_body()
    crank_arm_carriage = carriage(pivot_base, "crank_arm_carriage", x=29.3, y=-34.93, z=7.5)
    spacer_carriage = sliding_spinning_carriage(pivot_base, "spacer_carriage", x=29.3, y=-34.93, z=8.4, rx=180)
    arm_washer_carriage = sliding_spinning_carriage_(crank_arm_carriage, "arm_washer_carriage", z=-4.83, rx=-180)
    screw_carriage = sliding_spinning_carriage__(arm_washer_carriage, "screw_carriage", z=-17.88)
    return s3d.assembly(
        "pivoting_crank", pivot_base, crank_arm_carriage, spacer_carriage, arm_washer_carriage, screw_carriage
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_arm_carriage = s3d.at(crank_arm_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", crank_arm_carriage, frame, kind="prismatic", range=(0, 0.9))
    s3d.joint(f"{name}_spin", crank_arm_carriage, frame, kind="continuous")
    return crank_arm_carriage


def sliding_spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer_carriage = s3d.at(spacer_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", spacer_carriage, frame, kind="prismatic", range=(0, 0.9))
    s3d.joint(f"{name}_spin", spacer_carriage, frame, kind="continuous")
    return spacer_carriage


def sliding_spinning_carriage_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm_washer_carriage = s3d.at(arm_washer_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", arm_washer_carriage, frame, kind="prismatic", range=(-4.8, 0))
    s3d.joint(f"{name}_spin", arm_washer_carriage, frame, kind="continuous")
    return arm_washer_carriage


def sliding_spinning_carriage__(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    screw_carriage = s3d.at(screw_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", screw_carriage, frame, kind="prismatic", range=(-2.2, 2.2))
    s3d.joint(f"{name}_spin", screw_carriage, frame, kind="continuous")
    return screw_carriage


def pivot_base_body():
    pivot_washer_1 = s3d.transform(pivot_washer("pivot_washer_1", d=8, length=0.9, bore=2.7), x=29.3, y=-34.93, z=7.95)
    return s3d.group("pivot_base", pivot_washer_1)


def crank_arm_carriage_body(name):
    crank_arm_carriage_piece = s3d.transform(crank_arm(f"{name}_piece"), x=-29.34, y=34.92, z=-2.41)
    return s3d.group(name, crank_arm_carriage_piece)


def spacer_carriage_body(name):
    spacer_carriage_piece = s3d.transform(spacer_bushing(f"{name}_piece", d=4.5, length=8, bore=2.7), z=-4)
    return s3d.group(name, spacer_carriage_piece)


def arm_washer_carriage_body(name):
    arm_washer_carriage_piece = s3d.transform(pivot_washer(f"{name}_piece", d=8, length=0.9, bore=2.7), z=0.45)
    return s3d.group(name, arm_washer_carriage_piece)


def screw_carriage_body(name):
    screw_carriage_piece = s3d.transform(shoulder_screw(f"{name}_piece"), z=9.39, rx=90)
    return s3d.group(name, screw_carriage_piece)


def pivot_washer(name, d=8, length=0.9, bore=2.7):
    return tube(name, d, length, bore)


def spacer_bushing(name, d=4.5, length=8, bore=2.7):
    return tube(name, d, length, bore)


def crank_arm(
    name, w=147.57, d=88.9, t=4.83, hub_d=88.9, bore_d=43.18, bolt_r=34.16, small_d=4.04, large_d=5.08, arm_w=19.05
):
    hub_x = 29.34
    hub = s3d.at(s3d.extrude(name, s3d.circle(hub_d), t, both=True), x=hub_x)
    arm_len = w - hub_x - hub_d / 2
    arm = s3d.at(s3d.extrude(name, s3d.rect(arm_len, arm_w, r=arm_w / 4), t, both=True), x=-(w - arm_len) / 2)
    s3d.join(hub, arm)
    s3d.hole(hub, bore_d, on=(hub_x, 0))
    s3d.hole(hub, small_d, on=s3d.ring(4, bolt_r).move(x=hub_x))
    s3d.hole(hub, large_d, on=s3d.ring(4, 34.92).move(x=hub_x))
    return hub


def shoulder_screw(
    name,
    shaft_d=1.72,
    shaft_l=18.98,
    neck_d=1.93,
    neck_l=0.22,
    head_d=5.5,
    head_l=0.62,
    pitch=0.95,
    thread_d=2.4,
    recess_w=0.35,
    shaft_y=-1.12,
    neck_y=8.87,
    head_y=9.74,
    cap_y=8.44,
    recess_l=1.5,
):
    shaft = s3d.at(s3d.thread(name, thread_d, shaft_l, pitch), rx=-90, y=shaft_y - shaft_l / 2)
    core = s3d.at(s3d.extrude("root", s3d.circle(shaft_d), shaft_l, both=True), rx=-90, y=shaft_y)
    runout = s3d.at(
        s3d.cone("runout", shaft_d, neck_y - neck_l / 2 - (shaft_y + shaft_l / 2), d2=neck_d),
        rx=-90,
        y=shaft_y + shaft_l / 2,
    )
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), neck_l, both=True), rx=-90, y=neck_y)
    shoulder = s3d.at(
        s3d.cone("shoulder", neck_d, head_y - head_l / 2 - (neck_y - neck_l / 2), d2=neck_d + 0.8),
        rx=-90,
        y=neck_y - neck_l / 2,
    )
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), rx=-90, y=head_y)
    cap = dome_cap(head_d, cap_y, head_y - head_l / 2)
    screw = s3d.join(shaft, core, runout, neck, shoulder, head, cap)
    return cross_recess(screw, recess_w, recess_l, head_y)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def dome_cap(d, center, base):
    cap = s3d.at(s3d.sphere("cap", d), rx=-90, y=center - d / 2)
    return s3d.split(cap, s3d.Frame((0, base, 0), normal=(0, 1, 0)), keep="above")


def cross_recess(ob, width, length, floor):
    tool = s3d.at(s3d.extrude("slot", s3d.rect(width / 2, length), length * 2, taper=-5), rx=-90, y=floor)
    twin = s3d.transform(s3d.copy(tool), ry=90)
    return s3d.cut(ob, tool, twin)
