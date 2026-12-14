import sand3d as s3d


def storage_box():
    box = box_body()
    lid = spinning_lid(box, "lid", x=0.01, y=-19.98, z=-0.01, ry=-90)
    door = spinning_door(lid, "door", x=100, y=2.5, rz=-180)
    return s3d.assembly("storage_box", box, lid, door)


def spinning_lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid = s3d.at(lid_body(name), on=frame)
    s3d.joint(f"{name}_spin", lid, frame, kind="continuous")
    return lid


def spinning_door(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door = s3d.at(door_body(name), on=frame)
    s3d.joint(f"{name}_spin", door, frame, kind="continuous")
    return door


def box_body():
    shell = s3d.transform(box_shell("box_box_shell"), x=0.01, y=52.52, z=49.99, rx=180)
    lid_panel = s3d.transform(block("box_lid_panel_1", 250, 100, 2.5), x=0.01, y=-69.87, z=101.12)
    return s3d.group("box", shell, lid_panel)


def lid_body(name):
    piece = s3d.transform(block(f"{name}_piece", 250, 100, 2.5), x=50, y=1.25, z=0, ry=90, rz=90)
    return s3d.group(name, piece)


def door_body(name):
    piece = s3d.transform(block(f"{name}_piece", 250, 2.5, 110), x=1.25, y=55, z=0, ry=90, rz=90)
    return s3d.group(name, piece)


def box_shell(name, w=250, d=150, h=100, t=2.5):
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * t, d - 2 * t), h), z=-h / 2 + t)
    s3d.cut(outer, cavity)
    return outer


def block(name, sx=250, sy=2.5, sz=110):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
