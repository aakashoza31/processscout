import sand3d as s3d
import math


def printer_carriage():
    carriage = carriage_body()
    left_rear_wheel = wheel(carriage, "left_rear_wheel", x=-30.41, y=-10, z=16.07)
    left_front_wheel = spinning_wheel(carriage, "left_front_wheel", x=-30.41, y=10, z=16.07)
    right_front_wheel = wheel(carriage, "right_front_wheel", x=16.09, y=10, z=16.07)
    pen_tool = pen_carriage(carriage, "pen_tool", x=47.25, y=0.02, z=18.34, ry=90)
    right_rear_wheel = wheel(carriage, "right_rear_wheel", x=16.09, y=-10, z=16.07)
    return s3d.assembly(
        "printer_carriage", carriage, left_rear_wheel, left_front_wheel, right_front_wheel, pen_tool, right_rear_wheel
    )


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body_obj = s3d.at(wheel_body(name), on=frame)
    s3d.joint(f"{name}_spin", wheel_body_obj, frame, kind="continuous")
    return wheel_body_obj


def spinning_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body_obj = s3d.at(left_front_wheel_body(name), on=frame)
    s3d.joint(f"{name}_spin", wheel_body_obj, frame, kind="continuous")
    return wheel_body_obj


def pen_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pen_tool_obj = s3d.at(pen_tool_body(name), on=frame)
    s3d.joint(f"{name}_slide", pen_tool_obj, frame, kind="prismatic", range=(-9.4, 9.4))
    return pen_tool_obj


def carriage_body():
    shaft_1 = s3d.transform(shaft("shaft_1"), x=-30.41, y=10, z=11.07)
    shaft_2 = s3d.transform(shaft("shaft_2"), x=16.09, y=-10, z=11.07)
    plate = s3d.transform(carriage_plate("carriage_plate"), x=-6.45, y=0, z=5.57)
    shaft_3 = s3d.transform(shaft("shaft_3"), x=-30.41, y=-10, z=11.07)
    shaft_4 = s3d.transform(shaft("shaft_4"), x=16.09, y=10, z=11.07)
    return s3d.group("carriage", shaft_1, shaft_2, plate, shaft_3, shaft_4)


def wheel_body(name):
    bearing = s3d.transform(tube(f"{name}_ball_bearing", 8.9, 3.9, 3.8), z=-1.95)
    washer_obj = s3d.transform(tube(f"{name}_washer", 7, 1, 4.2), z=-4.4)
    wheel_obj = s3d.transform(v_wheel(f"{name}_v_wheel"), z=-1.95)
    return s3d.group(name, bearing, washer_obj, wheel_obj)


def left_front_wheel_body(name):
    wheel_obj = s3d.transform(v_wheel(f"{name}_v_wheel"), z=-1.95)
    bearing = s3d.transform(tube(f"{name}_ball_bearing", 8.9, 3.9, 3.8), z=-1.95)
    washer_obj = s3d.transform(tube(f"{name}_washer", 7, 1, 4.2), z=-4.4)
    return s3d.group(name, wheel_obj, bearing, washer_obj)


def pen_tool_body(name):
    piece = s3d.transform(pen_holder(f"{name}_piece"), x=1.66, z=-47.2, ry=-90)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def shaft(name, stem_d=3.6, stem_l=11, head_d=7, head_l=1):
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=-0.5)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), z=5.5)
    return s3d.join(stem, head)


def v_wheel(name, bore_d=9.5, outer_d=13.4, thickness=3.9, cone_d=10.5, pitch=2.45):
    inner = bore_d / 2
    small = cone_d / 2
    large = outer_d / 2
    half = thickness / 2
    profile = [
        (inner, -half),
        (small, -half),
        (large, -half + (large - small)),
        (large, half - (large - small)),
        (small, half),
        (inner, half),
    ]
    return s3d.revolve(name, profile)


def carriage_plate(name, w=55, d=58, t=11, skin=4, hole_d=4.2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate = underside(plate, w, d, t, skin)
    bosses = s3d.at(
        s3d.cylinder("mounting pads", 7, 2), on=s3d.grid(1, 2, 0, 20, on=s3d.Frame(origin=(-23.96, 0, 0.5)))
    )
    s3d.join(plate, bosses)
    plate = window_cut(plate, t)
    plate = mounting_holes(plate, hole_d)
    return plate


def mounting_holes(plate, diameter):
    s3d.hole(plate, diameter, on=s3d.grid(2, 2, 46.5, 20, on=s3d.Frame(origin=(-0.71, 0, 0))))
    s3d.hole(plate, diameter / 3, on=s3d.grid(2, 1, 28, on=s3d.Frame(origin=(-1.75, 13, 0))))
    return plate


def window_cut(plate, height):
    tool = s3d.extrude("window", s3d.rect(23.5, 13), height * 2, both=True)
    s3d.cut(plate, s3d.at(tool, x=-1.75, y=13))
    tool = s3d.extrude("window ledge", s3d.rect(33.5, 13), height)
    s3d.cut(plate, s3d.at(tool, x=-1.75, y=13, z=-0.5))
    return plate


def underside(plate, width, depth, height, skin):
    relief_depth = height - skin
    milling_boundary = [
        (-24, -3.5),
        (-13.5, 6.5),
        (-6.5, 0),
        (-2.2, 0),
        s3d.arc(center=(-2.2, 15.4), r=15.4, start=270, end=302),
        (6, 3),
        (16.8, 3),
        (16.8, -15.5),
        (15.3, -15.5),
        (12.4, -20),
        (12.4, -26),
        (8.4, -26),
        (8.4, -20),
        s3d.tangent_arc((7.4, -19)),
        (-2.5, -19),
        (-6.5, -24),
        (-6.5, -26),
        (-11, -26),
        (-18, -19.5),
        (-12.8, -14),
    ]
    tool = s3d.extrude("relief", s3d.poly(milling_boundary), relief_depth)
    s3d.cut(plate, s3d.at(tool, z=-height / 2))
    right = s3d.extrude("side clearance", s3d.rect(width / 2 - 16, depth), 5)
    s3d.cut(plate, s3d.at(right, x=(width / 2 + 16) / 2, z=-height / 2))
    left = s3d.extrude("edge rebate", s3d.rect(3, depth), relief_depth)
    s3d.cut(plate, s3d.at(left, x=-width / 2 + 1.5, z=-height / 2))
    corner = s3d.extrude("corner clearance", s3d.rect(4.29, 8), relief_depth)
    s3d.cut(plate, s3d.at(corner, x=-24.5 + 4.29 / 2, y=-depth / 2 + 4, z=-height / 2))
    rear = s3d.extrude("rear clearance", s3d.rect(width * 2, 9.5), 5)
    s3d.cut(plate, s3d.at(rear, y=depth / 2 - 9.5 / 2, z=-height / 2))
    tongue = s3d.extrude("rear tongue", s3d.rect(12, 8), 5)
    s3d.join(plate, s3d.at(tongue, x=-2.5, y=23.5, z=-3.5))
    rebate = s3d.extrude("rear lip", s3d.rect(width * 2, 1.5), relief_depth)
    s3d.cut(plate, s3d.at(rebate, y=depth / 2 - 1.5 / 2, z=-height / 2))
    return plate


def pen_holder(name, length=94.4, width=20.68, height=10.16, shoulder=5.34, flange=3, stop=9.47):
    half_h = height / 2
    waist = height / 4
    bottom = height / 2
    profile = s3d.poly(
        [
            (-half_h, -width / 2),
            (-half_h, width / 2),
            (flange - half_h, width / 2),
            (flange - half_h, shoulder),
            (0, shoulder),
            (waist, waist),
            (half_h, bottom),
            (half_h, -bottom),
            (waist, -waist),
            (0, -shoulder),
            (flange - half_h, -shoulder),
            (flange - half_h, -width / 2),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, length, both=True), ry=90)
    return add_stop(rail, length, width, height, stop)


def add_stop(rail, length, width, height, stop):
    block = s3d.at(s3d.extrude("stop", s3d.rect(stop, width), height, both=True), x=-(length - stop) / 2)
    return s3d.join(rail, block)
