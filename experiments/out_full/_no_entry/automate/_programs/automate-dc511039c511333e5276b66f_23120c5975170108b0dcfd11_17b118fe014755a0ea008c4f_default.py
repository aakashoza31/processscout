import math
import sand3d as s3d


def three_wheel_robot():
    central_mount = central_mount_body()
    chassis = spinning_chassis(central_mount, "chassis", x=-15.24, y=-15.21, z=3.12)
    front_left = wheel_module(chassis, "front_left", x=-60.41, y=-60.41)
    front_right = wheel_module(chassis, "front_right", x=90.91, y=90.91)
    steering_linkage = linkage(chassis, "steering_linkage", x=34.5, y=-16.25, z=17.01, ry=90, rz=180)
    rear_left = wheel_module(chassis, "rear_left", x=-60.41, y=90.91)
    rear_right_hub = hub(chassis, "rear_right_hub", x=90.91, y=-60.41)
    motor_carriage = motor(steering_linkage, "motor_carriage", x=-23.01, y=-26.4, rz=-90)
    return s3d.assembly(
        "three_wheel_robot",
        central_mount,
        chassis,
        front_left,
        front_right,
        steering_linkage,
        rear_left,
        rear_right_hub,
        motor_carriage,
    )


def central_mount_body():
    bracket = s3d.transform(mounting_bracket("central_mount_mounting_bracket"), x=-0.24, y=-0.21, z=11.63)
    plate = s3d.transform(electronics_plate("central_mount_electronics_plate"), x=0.1, y=-0.26, z=27.68, rz=90)
    return s3d.group("central_mount", bracket, plate)


def spinning_chassis(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    chassis = s3d.at(chassis_body(name), on=frame)
    s3d.joint(f"{name}_spin", chassis, frame, kind="continuous")
    return chassis


def wheel_module(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hub = s3d.at(hub_body(f"{stem}_hub"), on=frame)
    s3d.joint(f"{stem}_hub_spin", hub, frame, kind="continuous")
    wheel_frame = s3d.local(hub, 0, 0, 18.92, -180, 0, 0)
    wheel = s3d.at(wheel_body(f"{stem}_wheel"), on=wheel_frame)
    s3d.joint(f"{stem}_wheel_spin", wheel, wheel_frame, kind="continuous")
    return s3d.assembly(stem, hub, wheel, hub=hub, wheel=wheel)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage = s3d.at(steering_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage, frame, kind="continuous")
    return linkage


def hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hub = s3d.at(hub_body(name), on=frame)
    s3d.joint(f"{name}_spin", hub, frame, kind="continuous")
    return hub


def motor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    motor = s3d.at(motor_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", motor, frame, kind="continuous")
    return motor


def chassis_body(name):
    piece = s3d.transform(part_g(f"{name}_piece"), x=15.25, y=15.25, z=9.01)
    return s3d.group(name, piece)


def hub_body(name):
    piece = s3d.transform(wheel_hub(f"{name}_piece"), z=9.46)
    return s3d.group(name, piece)


def steering_linkage_body(name):
    piece = s3d.transform(steering_link(f"{name}_piece"), x=-21.94, y=-31.5, z=-1.5, rx=180, rz=-90)
    return s3d.group(name, piece)


def wheel_body(name):
    piece = s3d.transform(wheel(f"{name}_piece"), z=-4)
    return s3d.group(name, piece)


def motor_carriage_body(name):
    piece = s3d.transform(drive_motor(f"{name}_piece"), x=-13.15, y=-5, z=14.08, rx=90)
    return s3d.group(name, piece)


# parts


def mounting_bracket(name, w=38, d=36, h=17.02, hole_d=3.2, notch_w=20, notch_depth=4):
    plate = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    plate = cut_edge_notches(plate, d, h, notch_w, notch_depth)
    s3d.hole(plate, hole_d, on=s3d.ring(4, 21.21, start=45))
    return plate


def cut_edge_notches(plate, d, h, notch_w, notch_depth):
    tool = s3d.extrude("notches", s3d.rect(notch_w, notch_depth), h + 2, both=True)
    tool = s3d.at(tool, y=d / 2 - notch_depth / 2)
    opposite = s3d.transform(s3d.copy(tool), mirror="y")
    return s3d.cut(plate, tool, opposite)


def wheel_hub(name):
    return s3d.at(s3d.extrude(name, s3d.circle(27.05), 18.92, both=True))


def electronics_plate(name, w=65, d=36.5, h=9, base_t=4, top_z=2.5, inset=4.5, edge=0.45, pin_d=3.5, pin_h=2, hole_d=2):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, chamfer=inset), base_t), z=-h / 2)
    flange = s3d.at(s3d.extrude("flange", s3d.rect(w, d, r=edge), 1.4), z=-1.9)
    main = s3d.at(s3d.extrude("cover", s3d.rect(w - 2 * inset, d - 2 * edge), top_z + 0.5), z=-0.5)
    plate = s3d.join(plate, flange, main)
    plate = corner_holes(plate, w, d, h, hole_d)
    plate = end_lugs(plate, w, top_z)
    pins = s3d.at(s3d.cylinder("pin", pin_d, pin_h), on=s3d.grid(2, 1, w / 2), x=2, y=-14.05, z=top_z)
    plate = s3d.join(plate, pins)
    bump = s3d.at(s3d.extrude("pad", s3d.rect(10, 16, r=2.5), 1.3), x=18.75, z=top_z)
    return s3d.join(plate, bump)


def corner_holes(plate, w, d, h, diameter):
    return s3d.hole(plate, diameter, on=s3d.grid(2, 2, w - 3.7, d - 3.7, on=s3d.Frame((0, 0, -h / 2))))


def end_lugs(plate, w, top_z):
    lug = s3d.extrude("lug", s3d.rect(3.7, 8.5), top_z + 0.5)
    lugs = s3d.at(lug, on=s3d.grid(2, 2, w - 3.7, 16), z=-0.5)
    return s3d.join(plate, lugs)


def wheel(name):
    ob = s3d.extrude(name, s3d.circle(127.0), 8.0, both=True)
    s3d.hole(ob, 5.0)
    return s3d.at(ob)


def steering_link(
    name,
    w=73,
    d=64.34,
    t=3,
    hole_d=3.2,
    hub_d=20,
    bore_d=10,
    hub_x=-5.1,
    hub_y=1.07,
    rim_r=31.4,
    tip_r=4,
    rail_x=26.5,
    notch_y=-14.93,
    ledge_y=-25.95,
    window_y=-7.93,
):
    tip_x = -21.09
    tip_y = d / 2 - tip_r
    outer = s3d.poly(
        [
            (-w / 2, hub_y),
            s3d.arc(center=(hub_x, hub_y), r=rim_r, start=180, end=150),
            (tip_x - tip_r * math.cos(math.radians(30)), tip_y + tip_r / 2),
            s3d.arc(center=(tip_x, tip_y), r=tip_r, start=150, end=60),
            (21.5, 8.2),
            (w / 2, -6.8),
            (w / 2, -24),
            (30.5, -d / 2),
            (30.5, ledge_y),
            (rail_x, ledge_y),
            (rail_x, notch_y),
            (-rail_x, notch_y),
            (-rail_x, ledge_y),
            (-30.5, ledge_y),
            (-30.5, -d / 2),
            (-w / 2, -24),
        ]
    )
    plate = s3d.extrude(name, outer, t, both=True)
    lightening_windows(plate, t, rail_x, window_y)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), t, both=True), x=hub_x, y=hub_y)
    s3d.join(plate, hub)
    link_bores(plate, hole_d, bore_d, hub_x, hub_y)
    return plate


def lightening_windows(ob, t, rail_x, base_y):
    s3d.pocket(
        ob,
        s3d.poly([(-rail_x, base_y), (-rail_x, 6.53), (-19, 19.52), (-4.23, 11), (-4.23, base_y)]),
        on=ob.face("top"),
    )
    s3d.pocket(
        ob, s3d.poly([(3.3, 6.64), (14.7, 0.06), (22.5, base_y), (-0.74, base_y), (-0.74, 6.64)]), on=ob.face("top")
    )


def link_bores(ob, d, bore_d, x, y):
    s3d.hole(ob, d, on=[(7, 13.06), (-15.5, 26.06), (31.5, -21.94), (27.48, -2.51), (-31.5, -21.94)])
    s3d.hole(ob, bore_d, on=(x, y))


def drive_motor(
    name,
    w=28.5,
    d=28.16,
    h=20,
    shaft_d=14,
    shaft_l=14,
    flange_d=17.5,
    flange_l=4.2,
    small_d=6.4,
    small_l=5.2,
    bore_d=2,
    bore_l=3,
    pitch=25,
    axis_y=-0.08,
    end_l=5.1,
):
    shoulder = -w / 2 + flange_l + shaft_l
    lap = bore_d / 100
    case = s3d.at(s3d.extrude(name, s3d.rect(end_l, d + 2 * axis_y), h, both=True), x=w / 2 - end_l / 2, y=axis_y)
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(small_l + lap, h), h, both=True), x=shoulder + (small_l + lap) / 2, y=axis_y
    )
    case = s3d.join(case, neck)
    small = round_shaft("small", small_d, small_l + lap, shoulder + (small_l + lap) / 2, axis_y - h / 2)
    rear = s3d.transform(s3d.copy(small), mirror="y", y=2 * axis_y)
    case = s3d.join(case, small)
    case = s3d.join(case, rear)
    shaft = round_shaft("shaft", shaft_d, shaft_l + 2 * lap, shoulder - shaft_l / 2, axis_y)
    case = s3d.join(case, shaft)
    flange = round_shaft("flange", flange_d, flange_l + lap, -w / 2 + (flange_l + lap) / 2, axis_y)
    case = s3d.join(case, flange)
    drill_mounts(case, bore_d, bore_l, w / 2 - bore_d / 2 - bore_d / 20, -h / 4, (pitch + bore_l) / 2, axis_y)
    return case


def round_shaft(name, d, length, x, y):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), x=x, y=y, ry=90)


def drill_mounts(ob, d, depth, x, z, half_depth, y):
    frame = s3d.Frame((x, y + half_depth, z), normal=(0, 1, 0))
    s3d.hole(ob, d, on=frame, depth=depth)
    frame = s3d.Frame((x, y - half_depth, z), normal=(0, -1, 0))
    s3d.hole(ob, d, on=frame, depth=depth)


def part_g(name, w=188.46, d=188.46, t=24.3, radius=107, bore=28.05, tray_w=47, tray_d=61, wall=4, floor=3, rail=6):
    corner = radius / math.sqrt(2)
    low = -12.01
    top = 4
    body = s3d.at(s3d.extrude(name, s3d.rect(tray_w, tray_d, r=5), top - low), z=low)
    boss = mount("mount", low, top, (w - 2 * corner) / 2 - 1.5)
    bosses = s3d.at(boss, on=s3d.ring(4, radius, start=45))
    side = s3d.at(beam("rail", 2 * corner, rail, low, top), x=corner)
    other = s3d.transform(s3d.copy(side), mirror="x")
    cross = s3d.transform(s3d.copy(side), rz=90)
    cross_other = s3d.transform(s3d.copy(cross), mirror="y")
    brace = s3d.at(beam("brace", 2 * radius, rail, low, top), rz=45)
    brace2 = s3d.transform(s3d.copy(brace), mirror="x")
    s3d.join(body, bosses, side, other, cross, cross_other, brace, brace2)
    s3d.pocket(
        body,
        s3d.rect(tray_w - 2 * wall, tray_d - 2 * wall, r=wall / 2),
        depth=top - low - floor,
        on=s3d.Frame((0, 0, top)),
    )
    cup_frames = s3d.ring(4, radius, start=45, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, bore, depth=top - low - floor, on=cup_frames, csk=(bore + 3.19, 80))
    s3d.hole(body, 8, on=cup_frames)
    for frame in cup_frames:
        s3d.hole(body, 3.2, on=s3d.ring(4, 10, on=frame))
    s3d.hole(body, 3.2, on=s3d.grid(2, 2, 32, 32))
    s3d.pocket(body, s3d.slot(17, 3.2), on=s3d.grid(2, 1, 38).turn(rz=90))
    s3d.join(body, tab("tab", wall, t / 2 - top, tray_d, top))
    return body


def beam(name, length, width, low, top):
    profile = s3d.poly(
        [
            (-width / 2, low + width),
            (0, low),
            (width / 2, low + width),
            (width / 2, top - width / 2),
            s3d.arc(center=(0, top - width / 2), r=width / 2, start=0, end=180),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)


def mount(name, low, top, radius):
    profile = s3d.poly(
        [
            (0, low),
            (radius - 3, low),
            s3d.spline([(radius - 3, low), (radius, low + 6), (radius, top - 6), (radius - 2, top)]),
            (0, top),
        ]
    )
    return s3d.revolve(name, profile)


def tab(name, width, height, depth, top):
    ob = s3d.extrude(name, s3d.rect(7, width), height)
    s3d.hole(ob, 2, on=s3d.Frame((0, -width / 2, height / 2), normal=(0, -1, 0)))
    return s3d.at(ob, on=s3d.grid(2, 2, 32, depth - width), z=top)
