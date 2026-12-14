import math
import sand3d as s3d


def bottle_jack():
    cylinder = cylinder_body()
    plunger_body = ram(cylinder, "plunger_body", y=8.4, z=87.61)
    return s3d.assembly("bottle_jack", cylinder, plunger_body, cylinder_body=cylinder, plunger_body=plunger_body)


def ram(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plunger_body = s3d.at(plunger_body_build(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", plunger_body, frame, kind="prismatic", range=(-34.1, 0))
    s3d.joint(f"{name}_spin", plunger_body, frame, kind="continuous")
    return plunger_body


def cylinder_body():
    oring_1 = s3d.transform(oring("oring_1"), x=0, y=8.4, z=9.5, rz=11.69)
    oring_2 = s3d.transform(oring("oring_2"), x=0, y=8.4, z=31.09, rz=11.69)
    jack_cylinder_piece = s3d.transform(jack_cylinder("jack_cylinder_piece"), x=0, y=8.4, z=45.57, rz=11.69)
    return s3d.group("cylinder_body", oring_1, oring_2, jack_cylinder_piece)


def plunger_body_build(name):
    plunger_piece = s3d.transform(plunger(f"{name}_plunger"), z=-2.78)
    pump_handle_piece = s3d.transform(pump_handle(f"{name}_pump_handle"), y=-18.85, z=38.5, rz=180)
    return s3d.group(name, plunger_piece, pump_handle_piece)


def plunger(name, flange_d=25.4, flange_h=6.35, shaft_d=19.05, shaft_h=94.46, tip_d=17.46, tip_h=0.79):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=-50.8)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_h), z=-44.45)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=tip_d), z=50.01)
    s3d.join(flange, shaft, tip)
    return flange


def pump_handle(name, large_d=25.4, small_d=15.88, spacing=42.86, thick=19.05, wall=3.175, edge_r=0.51):
    large_y = -18.85
    small_y = large_y + spacing
    a = math.degrees(math.asin((large_d - small_d) / (2 * spacing)))
    ca = math.cos(math.radians(a))
    sa = math.sin(math.radians(a))
    outline = s3d.poly(
        [
            (large_d / 2 * ca, large_y + large_d / 2 * sa),
            (small_d / 2 * ca, small_y + small_d / 2 * sa),
            s3d.arc(center=(0, small_y), r=small_d / 2, start=a, end=180 - a),
            (-large_d / 2 * ca, large_y + large_d / 2 * sa),
            s3d.arc(center=(0, large_y), r=large_d / 2, start=180 - a, end=360 + a),
        ]
    )
    body = s3d.extrude(name, outline, thick, both=True)
    body = s3d.fillet(body, edge_r, edges="top")
    body = end_bores(body, large_d - 2 * wall, small_d - 2 * wall, large_y, small_y)
    body = underside_relief(body, large_d / 2, small_d / 2, large_y, small_y, thick, wall, a)
    return body


def end_bores(body, large_bore, small_bore, large_y, small_y):
    body = s3d.hole(body, large_bore, on=(0, large_y))
    return s3d.hole(body, small_bore, on=(0, small_y))


def underside_relief(body, lower_r, upper_r, large_y, small_y, thick, wall, side_angle):
    low_angle = side_angle + math.degrees(math.acos((lower_r - wall) / lower_r))
    high_angle = side_angle - math.degrees(math.acos((upper_r - wall) / upper_r))
    lx = lower_r * math.cos(math.radians(low_angle))
    ly = large_y + lower_r * math.sin(math.radians(low_angle))
    ux = upper_r * math.cos(math.radians(high_angle))
    uy = small_y + upper_r * math.sin(math.radians(high_angle))
    profile = s3d.poly(
        [
            (lx, ly),
            (ux, uy),
            s3d.arc(center=(0, small_y), r=upper_r, start=high_angle, end=-180 - high_angle),
            (-lx, ly),
            s3d.arc(center=(0, large_y), r=lower_r, start=180 - low_angle, end=low_angle),
        ],
        fillet=wall / 2,
    )
    tool = s3d.at(s3d.extrude("relief", profile, thick - wall), z=-thick / 2)
    tool = s3d.fillet(tool, wall / 2, edges="top")
    return s3d.cut(body, tool)


def oring(name, major_d=38.1, cord=3.175):
    ring = s3d.torus(name, major_d, cord)
    ring = s3d.at(ring, z=-cord / 2)
    return ring


def jack_cylinder(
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
