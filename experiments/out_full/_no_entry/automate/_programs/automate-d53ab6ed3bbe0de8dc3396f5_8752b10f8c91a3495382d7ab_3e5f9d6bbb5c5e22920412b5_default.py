import math
import sand3d as s3d


def hand_pump():
    pump_housing = pump_housing_body()
    moving_plunger = pump_handle(pump_housing, "moving_plunger", y=8.1, z=87.61)
    return s3d.assembly("hand_pump", pump_housing, moving_plunger)


def pump_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_plunger = s3d.at(moving_plunger_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_plunger, frame, kind="prismatic", range=(-34.1, 0))
    s3d.joint(f"{name}_spin", moving_plunger, frame, kind="continuous")
    return moving_plunger


def pump_housing_body():
    oring_1 = s3d.transform(oring("oring_1_piece"), x=0, y=8.1, z=9.5, rz=11.69)
    oring_2 = s3d.transform(oring("oring_2_piece"), x=0, y=8.1, z=31.09, rz=11.69)
    cylinder_piece = s3d.transform(cylinder("cylinder_piece"), x=0, y=8.1, z=45.57, rz=11.69)
    return s3d.group("pump_housing", oring_1, oring_2, cylinder_piece)


def moving_plunger_body(name):
    plunger_piece = s3d.transform(plunger(f"{name}_plunger"), x=0, y=0, z=-2.78)
    lever_piece = s3d.transform(operating_lever(f"{name}_operating_lever"), x=0, y=-18.53, z=38.5, rz=180)
    return s3d.group(name, plunger_piece, lever_piece)


def plunger(name, flange_d=25.4, flange_h=6.35, shaft_d=19.05, shaft_h=94.46, tip_d=17.46, tip_h=0.79):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=-50.8)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_h), z=-44.45)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=tip_d), z=50.01)
    s3d.join(flange, shaft, tip)
    return flange


def operating_lever(
    name,
    width=25.4,
    length=63.5,
    thickness=19.05,
    nose_d=15.88,
    wall=3.175,
    pivot_y=-18.53,
    nose_y=24.34,
    bend_y=-4.89,
    roof_angle=20,
):
    lever = lever_blank(name, width, nose_d, pivot_y, nose_y, thickness)
    roof = roof_limit("roof", width, length, thickness, bend_y, width / 2, roof_angle)
    lever = s3d.intersect(lever, roof)
    cavity = lever_blank("cavity", width - 2 * wall, nose_d - 2 * wall, pivot_y, nose_y, thickness)
    inner_roof = roof_limit("inner_roof", width, length, thickness, bend_y, width / 2 - wall, roof_angle)
    cavity = s3d.intersect(cavity, inner_roof)
    nose_core = s3d.at(s3d.extrude("nose_core", s3d.circle(nose_d), thickness * 2, both=True), y=nose_y)
    cavity = s3d.cut(cavity, nose_core)
    lever = s3d.cut(lever, cavity)
    boss = s3d.at(s3d.cylinder("pivot_boss", width / 2, thickness - wall), y=pivot_y, z=-thickness / 2)
    lever = s3d.join(lever, boss)
    lever = pivot_holes(lever, wall * 2, nose_d - 2 * wall, pivot_y, nose_y)
    return lever


def lever_blank(name, large_d, small_d, low_y, high_y, height):
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-large_d / 2, low_y),
                (large_d / 2, low_y),
                (small_d / 2, high_y),
                (-small_d / 2, high_y),
            ]
        ),
        height,
        both=True,
    )
    low = s3d.at(s3d.extrude("heel", s3d.circle(large_d), height, both=True), y=low_y)
    high = s3d.at(s3d.extrude("tip", s3d.circle(small_d), height, both=True), y=high_y)
    return s3d.join(body, low, high)


def roof_limit(name, width, length, height, bend_y, radius, angle):
    center_z = height / 2 - width / 2
    a = math.radians(angle)
    end_y = bend_y + radius * math.sin(a)
    end_z = center_z + radius * math.cos(a)
    outline = s3d.poly(
        [
            (-length, -height),
            (length, -height),
            (length, end_z - (length - end_y) * math.tan(a)),
            (end_y, end_z),
            s3d.arc(center=(bend_y, center_z), r=radius, start=90 - angle, end=90),
            (-length, center_z + radius),
        ]
    )
    return s3d.extrude(name, outline, width * 2, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))


def pivot_holes(ob, pivot_d, nose_d, pivot_y, nose_y):
    ob = s3d.hole(ob, pivot_d, on=(0, pivot_y))
    return s3d.hole(ob, nose_d, on=(0, nose_y))


def oring(name, major_d=38.1, cord=3.175):
    ring = s3d.torus(name, major_d, cord)
    ring = s3d.at(ring, z=-cord / 2)
    return ring


def cylinder(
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
