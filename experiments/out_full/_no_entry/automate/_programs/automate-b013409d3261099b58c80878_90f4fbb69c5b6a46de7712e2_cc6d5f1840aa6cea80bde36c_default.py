import sand3d as s3d


def roller_lever_tool():
    pivot_wheels = pivot_wheels_body()
    lever = spinning_lever(pivot_wheels, "lever", x=130.46, y=22.21, z=18.43, rx=-90)
    roller_carrier = carrier(lever, "roller_carrier", x=-200.33, y=-4.06)
    return s3d.assembly("roller_lever_tool", pivot_wheels, lever, roller_carrier)


def spinning_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(name), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller_carrier = s3d.at(roller_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", roller_carrier, frame, kind="continuous")
    return roller_carrier


def pivot_wheels_body():
    pivot_wheel_1 = s3d.transform(rod("pivot_wheels_pivot_wheel_1", 36.83, 6.35), x=130.46, y=-25.41, z=18.43)
    pivot_wheel_2 = s3d.transform(rod("pivot_wheels_pivot_wheel_2", 36.83, 6.35), x=130.46, y=25.39, z=18.43)
    axle_pin_2 = s3d.transform(rod("pivot_wheels_axle_pin_2", 4.76, 44.45), x=130.46, y=-0.01, z=18.43)
    return s3d.group("pivot_wheels", pivot_wheel_1, pivot_wheel_2, axle_pin_2)


def lever_body(name):
    lever_piece = s3d.transform(lever_arm(f"{name}_piece"), x=-130.49, y=-21.03, z=-22.22, rx=90)
    return s3d.group(name, lever_piece)


def roller_carrier_body(name):
    axle_pin = s3d.transform(rod(f"{name}_axle_pin", 4.76, 44.45), z=-22.23, rx=90)
    roller_1 = s3d.transform(rod(f"{name}_roller_1", 38.1, 25.4), z=-57.15, rx=90)
    roller_2 = s3d.transform(rod(f"{name}_roller_2", 38.1, 25.4), z=12.7, rx=90)
    return s3d.group(name, axle_pin, roller_1, roller_2)


def lever_arm(name, length=310.96, width=38.1, height=64.65, web=12.7, hole_d=4.76, edge_r=2.54):
    left = -146.44
    right = 153.55
    top = height / 2
    bottom = -28.69
    upper = [(left, top), (-100, 32), (-60, 28), (-20, 15), (30, -1), (75, -4), (118, -6), (140, -11), (right, -20)]
    lower = [
        (right, -20),
        (153, -26),
        (145, bottom),
        (118, bottom),
        (118, -22.34),
        (31, -22.34),
        (31, bottom),
        (-10, bottom),
        (-65, -26),
        (-95, -24),
        (-115, -10),
        (left, -2),
    ]
    outline = s3d.poly([s3d.spline(upper), s3d.spline(lower[:3]), *lower[3:9], s3d.spline(lower[8:]), (left, top)])
    part = side_prism(name, outline, web, edge_r)
    heel = s3d.poly(
        [s3d.spline(upper[:4]), (31, bottom), (-10, bottom), (-65, -26), s3d.spline(lower[9:]), (left, top)]
    )
    s3d.join(part, side_prism("heel", heel, width, edge_r))
    tip = s3d.poly([(94, -5), s3d.spline([(94, -5), *upper[6:]]), s3d.spline(lower[:3]), *lower[3:6], (94, -22.34)])
    s3d.join(part, side_prism("tip", tip, width, edge_r))
    cross_bore(part, hole_d, -69.84, -16.97, width)
    cross_bore(part, hole_d, 130.49, -21.03, width)
    s3d.hole(part, 9.53, depth=web, on=s3d.Frame((left, 0, 11.56), normal=(-1, 0, 0)))
    return part


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def side_prism(name, profile, width, r):
    ob = s3d.extrude(name, profile, width, both=True)
    s3d.fillet(ob, r, edges="top bottom")
    return s3d.at(ob, rx=90)


def cross_bore(part, diameter, x, z, width):
    return s3d.hole(part, diameter, on=s3d.Frame((x, -width / 2, z), normal=(0, -1, 0)))
