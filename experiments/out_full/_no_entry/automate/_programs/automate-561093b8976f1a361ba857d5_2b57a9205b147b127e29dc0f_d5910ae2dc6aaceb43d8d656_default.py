import sand3d as s3d


def corner_shelf():
    base_support = base_support_body()
    wedge_support = shelf_mount(base_support, "wedge_support", x=935, y=-140.07, z=49.97, ry=90)
    shelf_support = shelf(wedge_support, "shelf_support", x=-50, y=-0.54, rz=-62.6)
    back_support = spinning_support_(shelf_support, "back_support", x=213.3, y=-282.61, rz=143.28)
    return s3d.assembly("corner_shelf", base_support, wedge_support, shelf_support, back_support)


def shelf_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    name = s3d.at(wedge_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name.name}_spin", name, frame, kind="continuous")
    return name


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    name = s3d.at(shelf_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name.name}_spin", name, frame, kind="continuous")
    return name


def spinning_support_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    name = s3d.at(back_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name.name}_spin", name, frame, kind="continuous")
    return name


def base_support_body():
    base_panel_piece = s3d.transform(
        block("base_support_piece", 1870, 700, 100), x=0, y=209.93, z=49.97, rx=0, ry=0, rz=0
    )
    return s3d.group("base_support", base_panel_piece)


def wedge_support_body(name):
    joining_wedge_piece = s3d.transform(
        block(f"{name}_piece", 1870, 22.53, 44.86), x=-24.9, y=-0.22, z=-935, rx=0, ry=-90, rz=27.4
    )
    return s3d.group(name, joining_wedge_piece)


def shelf_support_body(name):
    middle_shelf_piece = s3d.transform(
        middle_shelf(f"{name}_piece"), x=106.92, y=-140.89, z=-935, rx=0, ry=90, rz=53.28
    )
    return s3d.group(name, middle_shelf_piece)


def back_support_body(name):
    back_panel_piece = s3d.transform(
        block(f"{name}_piece", 1870, 360, 100), x=-74.15, y=171.47, z=-935, rx=0, ry=90, rz=7.86
    )
    return s3d.group(name, back_panel_piece)


def middle_shelf(name, length=1870, depth=340, thickness=100):
    return s3d.extrude(name, s3d.rect(length, depth), thickness, both=True)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
