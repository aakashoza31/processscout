import sand3d as s3d


def toy_cart():
    axle_support = axle_support_body()
    chassis = spinning_chassis(axle_support, "chassis", x=-70.47, y=-102.24, z=76.8, ry=-90)
    front_axle_wheel = axle_wheel(axle_support, "front_axle_wheel", x=-70.47, y=-102.24, z=76.8, ry=-90)
    front_left = wheel_mount(chassis, "front_left", x=-51.73, y=189.21, z=-28.23, rx=180)
    front_right = wheel_mount(chassis, "front_right", x=-51.73, y=189.21, z=-123.98, wheel_z=-0.01)
    rear = wheel_mount(chassis, "rear", z=-141.03)
    return s3d.assembly("toy_cart", axle_support, chassis, front_axle_wheel, front_left, front_right, rear)


def spinning_chassis(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    chassis = s3d.at(chassis_body(name), on=frame)
    s3d.joint(f"{name}_spin", chassis, frame, kind="continuous")
    return chassis


def axle_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(wheel_body(name), on=frame)
    s3d.joint(f"{name}_spin", axle, frame, kind="continuous")
    return axle


def wheel_mount(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0, wheel_z=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_body(f"{stem}_spindle"), on=frame)
    s3d.joint(f"{stem}_spindle_spin", spindle, frame, kind="continuous")
    wheel_frame = s3d.local(spindle, 0, 0, wheel_z, 180, 0, 0)
    wheel = s3d.at(wheel_body(f"{stem}_wheel"), on=wheel_frame)
    s3d.joint(f"{stem}_wheel_spin", wheel, wheel_frame, kind="continuous")
    return s3d.assembly(stem, spindle, wheel, spindle=spindle, wheel=wheel)


def axle_support_body():
    axle_shaft_piece = axle_shaft("axle_shaft_piece")
    axle_shaft_piece = s3d.transform(axle_shaft_piece, x=-59.68, y=-102.24, z=76.8, ry=90)
    return s3d.group("axle_support", axle_shaft_piece)


def chassis_body(name):
    chassis_piece = cart_chassis(f"{name}_piece")
    chassis_piece = s3d.transform(chassis_piece, x=-14.78, y=102.2, z=-71.42, ry=90, rz=15.29)
    return s3d.group(name, chassis_piece)


def wheel_body(name):
    wheel_piece = wheel(f"{name}_piece")
    wheel_piece = s3d.transform(wheel_piece, z=0.32, rx=180)
    return s3d.group(name, wheel_piece)


def spindle_body(name):
    spindle_piece = wheel_spindle(f"{name}_piece")
    spindle_piece = s3d.transform(spindle_piece, z=10.79)
    return s3d.group(name, spindle_piece)


def axle_shaft(name):
    return rod(name, d=7.57, length=21.59)


def wheel_spindle(name):
    return rod(name, d=7.61, length=21.59)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def wheel(name, diameter=38.77, bore_d=10.08, hub_d=13.21, disk_h=8.89, hub_h=4.45):
    disk = s3d.extrude(name, s3d.circle(diameter), disk_h, both=True)
    disk = s3d.at(disk, z=-hub_h / 2)
    hub = s3d.extrude("hub", s3d.circle(hub_d), hub_h, both=True)
    hub = s3d.at(hub, z=disk_h / 2)
    s3d.join(disk, hub)
    s3d.hole(disk, bore_d, depth=hub_h, on=disk.face("top"))
    return disk


def cart_chassis(
    name,
    w=115.35,
    d=284.36,
    t=25.4,
    lug_left=-49.83,
    lug_right=48.01,
    lug_y=-116.6,
    lug_top=-88.35,
    neck_left=-13.15,
    neck_right=20.9,
    bar_left=-21.6,
    bar_right=30.97,
    bar_low=79.2,
    bar_high=108.15,
    nose_x=3.71,
    nose_y=121.16,
    nose_d=42.05,
    rib_left=-18.3,
    rib_right=26.7,
    rib_length=103.2,
):
    outline = s3d.poly(
        [
            (-w / 2, 21),
            (-w / 2, -72.85),
            (-43, lug_top),
            (lug_left, lug_top),
            (lug_left, lug_y),
            (-17.7, lug_y),
            (4.5, -d / 2),
            (23, lug_y),
            (lug_right, lug_y),
            (lug_right, lug_top),
            (42, lug_top),
            (53.6, -74),
            (w / 2, 21),
            (27, 45),
            (neck_right, 62),
            (neck_right, bar_low),
            (bar_right, bar_low),
            (bar_right, bar_high),
            (neck_right, bar_high),
            (nose_x + nose_d / 2 * 0.866, nose_y + nose_d / 4),
            s3d.arc(center=(nose_x, nose_y), r=nose_d / 2, start=30, end=150),
            (neck_left, bar_high),
            (bar_left, bar_high),
            (bar_left, bar_low),
            (neck_left, bar_low),
            (neck_left, 62),
            (-19, 45),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, t), z=-t)
    rib = raised_web("web", rib_left, rib_right, rib_length, t)
    return s3d.join(base, rib)


def raised_web(name, left, right, length, height):
    return s3d.extrude(name, s3d.poly([(left, 0), (right, 0), ((left + right) / 2, -length)]), height)
