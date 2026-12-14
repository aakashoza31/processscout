import sand3d as s3d


def two_wheel_cart():
    crossbar_assembly = crossbar_assembly_body()
    left_handle = cart_handle(crossbar_assembly, "left_handle", x=-374.88, y=-11.5, z=686.9, rx=90, ry=-29.21, rz=180)
    left_wheel = wheel_axle(crossbar_assembly, "left_wheel", x=450.02, z=673.9, ry=-90)
    right_wheel = wheel_axle(crossbar_assembly, "right_wheel", x=-529.98, z=673.9, ry=-90)
    right_handle = cart_handle(crossbar_assembly, "right_handle", x=374.92, y=11.5, z=686.9, rx=90, ry=-29.21)
    return s3d.assembly("two_wheel_cart", crossbar_assembly, left_handle, left_wheel, right_wheel, right_handle)


def cart_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle = s3d.at(handle_body(f"{name}_handle"), on=frame)
    s3d.joint(f"{name}_spin", handle, frame, kind="continuous")
    return handle


def wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel = s3d.at(wheel_body(f"{name}_wheel"), on=frame)
    s3d.joint(f"{name}_spin", wheel, frame, kind="continuous")
    return wheel


def crossbar_assembly_body():
    mounting_pin_1 = s3d.transform(mounting_pin("mounting_pin_1"), x=388.41, y=0, z=626.9, rx=90, ry=0, rz=0)
    mounting_pin_2 = s3d.transform(mounting_pin("mounting_pin_2"), x=374.92, y=0, z=686.9, rx=90, ry=0, rz=0)
    mounting_pin_3 = s3d.transform(mounting_pin("mounting_pin_3"), x=-388.38, y=0, z=626.9, rx=90, ry=0, rz=0)
    crossbar_piece = s3d.transform(crossbar("crossbar"), x=0.02, y=0, z=656.9)
    mounting_pin_4 = s3d.transform(mounting_pin("mounting_pin_4"), x=-374.88, y=0, z=686.9, rx=90, ry=0, rz=0)
    return s3d.group(
        "crossbar_assembly", mounting_pin_1, mounting_pin_2, mounting_pin_3, crossbar_piece, mounting_pin_4
    )


def handle_body(name):
    piece = s3d.transform(handle(f"{name}_piece"), x=0, y=-380, z=11.5, rx=-90)
    return s3d.group(name, piece)


def wheel_body(name):
    piece = s3d.transform(wheel(f"{name}_piece"), z=-40, ry=90)
    return s3d.group(name, piece)


def mounting_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 40.0, both=True))


def handle(name, w=25, d=25, length=800):
    wall = (w - 21) / 2
    outer = s3d.extrude("outer", s3d.rect(w, d), length, both=True)
    inner = s3d.extrude("inner", s3d.rect(w - 2 * wall, d - 2 * wall), length + 2, both=True)
    return s3d.cut(outer, inner)


def wheel(name):
    ob = s3d.extrude(name, s3d.circle(260.0), 80.0, both=True)
    s3d.hole(ob, 20.0)
    return s3d.at(ob, ry=90)


def crossbar(name, length=900, width=20, height=50, wall=2):
    outer = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    inner = s3d.extrude("inner_tunnel", s3d.rect(height - 2 * wall, width - 2 * wall), length + 2, both=True)
    inner = s3d.at(inner, ry=90)
    return s3d.cut(outer, inner)
