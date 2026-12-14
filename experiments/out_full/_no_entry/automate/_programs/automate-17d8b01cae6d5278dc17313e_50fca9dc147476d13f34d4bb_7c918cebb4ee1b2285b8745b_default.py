import math
import sand3d as s3d


def hydraulic_ram():
    cylinder_housing = cylinder_housing_body()
    ram = sliding_spinning_ram(cylinder_housing, "ram", y=4.5, z=87.61)
    return s3d.assembly("hydraulic_ram", cylinder_housing, ram, cylinder_housing=cylinder_housing, ram=ram)


def sliding_spinning_ram(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ram = s3d.at(ram_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", ram, frame, kind="prismatic", range=(-34.1, 0))
    s3d.joint(f"{name}_spin", ram, frame, kind="continuous")
    return ram


def cylinder_housing_body():
    oring_1 = s3d.transform(oring("cylinder_housing_oring_1"), x=0, y=4.5, z=9.5, rz=11.69)
    oring_2 = s3d.transform(oring("cylinder_housing_oring_2"), x=0, y=4.5, z=31.09, rz=11.69)
    cylinder_piece = s3d.transform(cylinder("cylinder_housing_cylinder"), x=0, y=4.5, z=45.57, rz=11.69)
    return s3d.group("cylinder_housing", oring_1, oring_2, cylinder_piece)


def ram_body(name):
    ram_plunger = s3d.transform(plunger(f"{name}_plunger"), x=0, y=0, z=-2.78)
    ram_handle = s3d.transform(handle(f"{name}_handle"), x=-0.28, y=-15.84, z=38.5, rz=180)
    return s3d.group(name, ram_plunger, ram_handle)


def plunger(name, flange_d=25.4, flange_h=6.35, shaft_d=19.05, shaft_h=94.46, tip_d=17.46, tip_h=0.79):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=-50.8)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_h), z=-44.45)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=tip_d), z=50.01)
    s3d.join(flange, shaft, tip)
    return flange


def handle(
    name,
    width=24.69,
    length=55.81,
    height=19.05,
    outer=24.13,
    bore=19.05,
    hub_x=-0.28,
    hub_y=-15.84,
    wall=2.54,
    lean=6,
    shoulder_y=-1,
    tip_top=-1.1,
    top_drop=0.51,
):
    hub = s3d.extrude(name, s3d.circle(outer), height, both=True)
    s3d.hole(hub, bore)
    hub = s3d.at(hub, x=hub_x, y=hub_y)
    lever = lever_plate("lever", length / 2 - hub_y, height, wall, shoulder_y - hub_y, tip_top, top_drop)
    lever = s3d.at(lever, rx=90, rz=90 + lean, x=width / 2 - wall / 2, y=hub_y)
    return s3d.join(hub, lever)


def lever_plate(name, reach, height, wall, shoulder, tip_top, top_drop):
    outline = s3d.poly(
        [
            (0, -height / 2),
            (reach, -height / 2),
            (reach, tip_top),
            (shoulder, height / 2 - top_drop),
            (0, height / 2 - top_drop),
        ]
    )
    return s3d.extrude(name, outline, wall, both=True)


def oring(name, major_d=38.1, cord=3.175):
    ring = s3d.torus(name, major_d, cord)
    return s3d.at(ring, z=-cord / 2)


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
        "head", s3d.offset(s3d.polygon(6, (flat - 2 * corner) / math.cos(math.radians(30))), corner), height
    )
    head = s3d.at(head, z=base, rz=30)
    roof = s3d.at(s3d.cone("roof", crown_d + 2 * height * math.tan(math.radians(60)), height, d2=crown_d), z=base)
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
