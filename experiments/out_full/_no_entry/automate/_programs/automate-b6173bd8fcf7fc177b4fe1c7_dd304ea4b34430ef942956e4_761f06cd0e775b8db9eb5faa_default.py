import math
import sand3d as s3d


def hand_pump():
    pump_housing = pump_housing_body()
    actuator = sliding_spinning_actuator(pump_housing, "actuator", y=8.1, z=87.61)
    return s3d.assembly("hand_pump", pump_housing, actuator)


def sliding_spinning_actuator(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    actuator = s3d.at(actuator_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", actuator, frame, kind="prismatic", range=(-34.1, 0))
    s3d.joint(f"{name}_spin", actuator, frame, kind="continuous")
    return actuator


def pump_housing_body():
    oring_1 = s3d.transform(oring("oring_1"), x=0, y=8.1, z=9.5, rz=11.69)
    oring_2 = s3d.transform(oring("oring_2"), x=0, y=8.1, z=31.09, rz=11.69)
    pump_cylinder_piece = s3d.transform(pump_cylinder("pump_cylinder"), x=0, y=8.1, z=45.57, rz=11.69)
    return s3d.group("pump_housing", oring_1, oring_2, pump_cylinder_piece)


def actuator_body(name):
    actuator_plunger = s3d.transform(plunger(f"{name}_plunger"), z=-2.78)
    actuator_pump_handle = s3d.transform(pump_handle(f"{name}_pump_handle"), y=-19.05, z=38.5, rx=180)
    return s3d.group(name, actuator_plunger, actuator_pump_handle)


def plunger(name, flange_d=25.4, flange_h=6.35, shaft_d=19.05, shaft_h=94.46, tip_d=17.46, tip_h=0.79):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=-50.8)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_h), z=-44.45)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=tip_d), z=50.01)
    s3d.join(flange, shaft, tip)
    return flange


def pump_handle(name, length=63.5, width=25.4, t=19.05, tip_d=15.88, big_d=19.05, small_d=9.53):
    heel_y = (width - length) / 2
    tip_y = (length - tip_d) / 2
    outline = handle_outline(width / 2, tip_d / 2, heel_y, tip_y)
    plate = s3d.extrude(name, outline, t, both=True)
    plate = handle_bores(plate, big_d, small_d, heel_y, tip_y)
    return plate


def handle_outline(heel_r, tip_r, heel_y, tip_y):
    angle = math.asin((heel_r - tip_r) / (tip_y - heel_y))
    degrees = math.degrees(angle)
    c = math.cos(angle)
    q = math.sin(angle)
    return s3d.poly(
        [
            (heel_r * c, heel_y + heel_r * q),
            (tip_r * c, tip_y + tip_r * q),
            s3d.arc(center=(0, tip_y), r=tip_r, start=degrees, end=180 - degrees),
            (-heel_r * c, heel_y + heel_r * q),
            s3d.arc(center=(0, heel_y), r=heel_r, start=180 - degrees, end=360 + degrees),
        ]
    )


def handle_bores(plate, big_d, small_d, heel_y, tip_y):
    plate = s3d.hole(plate, big_d, on=(0, heel_y))
    return s3d.hole(plate, small_d, on=(0, tip_y))


def oring(name, major_d=38.1, cord=3.175):
    ring = s3d.torus(name, major_d, cord)
    ring = s3d.at(ring, z=-cord / 2)
    return ring


def pump_cylinder(
    name,
    bore=25.4,
    body_d=38.1,
    flange_d=58.66,
    height=91.19,
    neck_d=35.56,
    shoulder_d=44.45,
    flange_t=3.17,
    head_flat=50.8,
    corner=5.08,
    top_bore=19.05,
    crown_d=23.46,
    port_d=6.35,
    relief=1.59,
):
    bottom = -height / 2
    flange_top = 13.205
    flange_bottom = flange_top - flange_t
    shoulder_bottom = -2.67
    neck_bottom = -32.89
    neck_top = -17.65
    profile = [
        (0, bottom),
        (body_d / 2 - relief, bottom),
        (body_d / 2, bottom + relief),
        (body_d / 2, neck_bottom),
        (neck_d / 2, neck_bottom),
        (neck_d / 2, neck_top),
        (body_d / 2, neck_top),
        (body_d / 2, shoulder_bottom),
        (shoulder_d / 2, shoulder_bottom),
        (shoulder_d / 2, flange_bottom),
        (flange_d / 2, flange_bottom),
        (flange_d / 2, flange_top),
        (0, flange_top),
    ]
    part = s3d.revolve(name, profile)
    part = hex_head(part, head_flat, corner, flange_top, height / 2, crown_d)
    part = central_bore(part, bore, top_bore, height, bottom, corner)
    part = ring_relief(part, body_d, relief, neck_bottom - port_d / 2)
    part = ring_relief(part, body_d, relief, neck_top + port_d / 2)
    part = radial_port(part, port_d, body_d / 2, -7.43)
    part = radial_port(part, port_d, neck_d / 2, (neck_top + neck_bottom) / 2)
    return part


def hex_head(part, flat, corner, base, top, crown_d):
    height = top - base
    head = s3d.extrude(
        "head",
        s3d.offset(s3d.polygon(6, (flat - 2 * corner) / math.cos(math.radians(30))), corner),
        height,
    )
    head = s3d.at(head, z=base, rz=30)
    roof = s3d.at(
        s3d.cone("roof", crown_d + 2 * height * math.tan(math.radians(60)), height, d2=crown_d),
        z=base,
    )
    return s3d.join(part, s3d.intersect(head, roof))


def central_bore(part, bore, top_bore, height, bottom, floor_t):
    floor = bottom + floor_t
    transition = 25.91
    taper_h = (bore - top_bore) / 2 / math.tan(math.radians(30))
    tool = s3d.revolve(
        "bore_profile",
        [
            (0, floor),
            (bore / 2, floor),
            (bore / 2, transition),
            (top_bore / 2, transition + taper_h),
            (top_bore / 2, height / 2 + 1),
            (0, height / 2 + 1),
        ],
    )
    return s3d.cut(part, tool)


def ring_relief(part, diameter, radius, z):
    tool = s3d.at(s3d.torus("relief", diameter, 2 * radius), z=z)
    return s3d.cut(part, tool)


def radial_port(part, diameter, radius, z):
    return s3d.hole(part, diameter, on=s3d.Frame((radius, 0, z), (1, 0, 0)), depth=radius)
