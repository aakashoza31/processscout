import math
import sand3d as s3d


def three_point_probe():
    hub_mount = hub_mount_body()
    center_probe = probe(hub_mount, "center_probe", x=-45.65, y=63.35, z=134.59, rx=-90, rz=-90)
    left = probe_assembly(hub_mount, "left", x=63.3, y=55.7, z=134.59, rx=90)
    right = probe_assembly(hub_mount, "right", x=63.3, y=63.35, z=126.93, rx=180)
    return s3d.assembly(
        "three_point_probe",
        hub_mount,
        center_probe,
        left,
        right,
        hub_mount=hub_mount,
        center_probe=center_probe,
        left_arm=left.arm,
        left_tip=left.tip,
        right_arm=right.arm,
        right_tip=right.tip,
    )


def probe(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    probe_obj = s3d.at(pointed_probe_body(name), on=frame)
    s3d.joint(f"{name}_slide", probe_obj, frame, kind="prismatic", range=(0, 116.6))
    return probe_obj


def probe_assembly(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm = s3d.at(arm_body(f"{stem}_arm"), on=frame)
    s3d.joint(f"{stem}_arm_slide", arm, frame, kind="prismatic", range=(-15.3, 0))
    tip_frame = s3d.local(arm, 0, 0, 101.3, 180, 0, 90)
    tip = s3d.at(pointed_probe_body(f"{stem}_tip"), on=tip_frame)
    s3d.joint(f"{stem}_tip_slide", tip, tip_frame, kind="prismatic", range=(0, 101.3))
    return s3d.assembly(stem, arm, tip, arm=arm, tip=tip)


def hub_mount_body():
    hub_mount_probe_hub = s3d.at(probe_hub("hub_mount_probe_hub"), x=63.3, y=63.35, z=134.59, rz=90)
    hub_mount_probe_rod = s3d.at(probe_rod("hub_mount_probe_rod"), x=5, y=63.35, z=134.59)
    return s3d.group("hub_mount", hub_mount_probe_hub, hub_mount_probe_rod)


def pointed_probe_body(name):
    piece = s3d.transform(pointed_probe(f"{name}_piece"), x=0, y=0, z=-12.83, rx=180, rz=90)
    return s3d.group(name, piece)


def arm_body(name):
    piece = s3d.transform(probe_rod(f"{name}_piece"), x=0, y=0, z=50.65, ry=90)
    return s3d.group(name, piece)


def pointed_probe(name, body_d=15.85, body_h=19.47, shaft_d=6.35, shaft_h=6.17, bore_d=2.26):
    bottom = -(body_h + shaft_h) / 2
    cone_base = bottom + shaft_h
    cone = s3d.at(s3d.cone("taper", body_d, body_h, d2=0), z=cone_base)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_h, both=True), z=bottom + shaft_h / 2)
    probe_obj = s3d.join(cone, shaft)
    s3d.hole(probe_obj, bore_d, depth=14.61, on=s3d.bbox(probe_obj, "-Z"))
    drill = s3d.at(s3d.cone("drill_point", bore_d, bore_d / 2, d2=0), z=2.12)
    return s3d.cut(probe_obj, drill)


def probe_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.18), 101.3, both=True), ry=90)


def probe_hub(name, size=15.32, bore_d=2.26):
    body = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    point_h = bore_d / (2 * math.tan(math.radians(59)))
    straight = size - 2 * point_h
    drill_x = s3d.at(s3d.extrude("x_drill", s3d.circle(bore_d), straight, both=True), ry=90)
    drill_y = s3d.at(s3d.extrude("y_drill", s3d.circle(bore_d), straight, both=True), rx=90)
    drill_z = s3d.extrude("z_drill", s3d.circle(bore_d), straight, both=True)
    x_tip = s3d.at(s3d.cone("x_point", bore_d, point_h), ry=90)
    y_tip = s3d.at(s3d.cone("y_point", bore_d, point_h), rx=90)
    z_tip = s3d.cone("z_point", bore_d, point_h)
    tools = [drill_x, drill_y, drill_z]
    for tool in (x_tip, y_tip, z_tip):
        tools.extend((s3d.at(s3d.copy(tool), z=size / 2 - point_h), s3d.at(s3d.copy(tool), z=-size / 2, rx=180)))
    s3d.cut(body, *tools)
    return body
