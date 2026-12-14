import sand3d as s3d
import math


def screw_clamp():
    part_b = part_b_body()
    sliding_carriage = screw_carriage(part_b, "sliding_carriage", x=8.21, y=-7.09, z=27.31, rx=90, ry=-34.5)
    return s3d.assembly("screw_clamp", part_b, sliding_carriage, part_b=part_b, sliding_carriage=sliding_carriage)


def screw_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.move(x=-6.81, y=4.56)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(0, 35.8))
    s3d.joint(f"{name}_spin", sliding_carriage, s3d.local(parent, 0.01, -7.09, 27.21, 90, -34.5, 0), kind="continuous")
    return sliding_carriage


def part_b_body():
    handle_sleeve_piece = s3d.transform(handle_sleeve("part_b_handle_sleeve_piece"), x=0.01, y=9.91, z=27.21)
    lead_screw_piece = s3d.transform(lead_screw("part_b_lead_screw_piece"), x=0.01, y=-13.11, z=27.21)
    screw_bushing_piece = s3d.transform(screw_bushing("part_b_screw_bushing_piece"), x=0.01, y=-2.14, z=27.21)
    retaining_collar_piece = s3d.transform(retaining_collar("part_b_retaining_collar_piece"), x=0.01, y=19.83, z=27.21)
    return s3d.group("part_b_body", handle_sleeve_piece, lead_screw_piece, screw_bushing_piece, retaining_collar_piece)


def sliding_carriage_body(name):
    side_rail_1 = s3d.transform(side_rail(f"{name}_side_rail_1"), x=-19.87, y=0, z=-25, rx=-90, rz=180)
    side_rail_2 = s3d.transform(side_rail(f"{name}_side_rail_2"), x=19.87, y=0, z=-25, rx=-90, rz=0)
    return s3d.group(name, side_rail_1, side_rail_2)


def handle_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(15.38), 34.0, both=True)
    s3d.hole(ob, 12.75)
    return s3d.at(ob, rx=90)


def lead_screw(name, length=84.5, base_d=14, flange_d=17.8, shaft_d=11, nose_d=7.45, tip_d=5.85, pitch=12.38):
    bottom = -44.75
    shoulder = bottom + base_d
    flange_end = shoulder + 2
    cone_start = -27.45
    cone_end = -16.35
    profile = [
        (0, bottom),
        (base_d / 2, bottom),
        (base_d / 2, shoulder),
        (flange_d / 2, shoulder),
        (flange_d / 2, flange_end),
        (7.3, flange_end),
        (7.3, cone_start),
        (shaft_d / 2, cone_end),
        (shaft_d / 2, 3.88),
        (4.925, 3.88),
        (4.455, 6.68),
        (4.5, 6.7),
        (4.5, 14.7),
        (4.4, 15.2),
        (nose_d / 2, 21.77),
        (nose_d / 2, 30.45),
        (3, 30.45),
        (3, 34.25),
        (tip_d / 2, 34.25),
        (tip_d / 2, bottom + length),
        (0, bottom + length),
    ]
    return s3d.at(s3d.revolve(name, profile), rx=-90)


def screw_bushing(name, outer_d=13.02, bore_d=12.02, length=9.89, bend_r=1, lip_d=9.59):
    profile = rolled_section(outer_d / 2, bore_d / 2, length / 2, bend_r, lip_d / 2)
    sleeve = s3d.revolve(name, profile)
    return s3d.at(sleeve, rx=90)


def rolled_section(ro, ri, half_length, bend, lip_radius):
    wall = ro - ri
    shoulder = ro - bend
    end = half_length - bend
    inner_bend = bend - wall
    curl = wall / 2
    return s3d.poly(
        [
            (ro, -end),
            (ro, end),
            s3d.arc(center=(shoulder, end), r=bend, start=0, end=90),
            (lip_radius, half_length),
            s3d.arc(center=(lip_radius, half_length - curl), r=curl, start=90, end=270),
            (shoulder, half_length - wall),
            s3d.arc(center=(shoulder, end), r=inner_bend, start=90, end=0),
            (ri, -end),
            s3d.arc(center=(shoulder, -end), r=inner_bend, start=0, end=-90),
            (lip_radius, -half_length + wall),
            s3d.arc(center=(lip_radius, -half_length + curl), r=curl, start=90, end=270),
            (shoulder, -half_length),
            s3d.arc(center=(shoulder, -end), r=bend, start=270, end=360),
        ]
    )


def side_rail(
    name,
    w=30.26,
    length=80,
    h=18,
    end_r=5,
    web=12,
    bore_d=15.29,
    bore_length=34,
    ridge_w=4,
    ridge_x=11.67,
    ridge_h=13.5,
    pitch=20,
):
    right = w / 2
    left = -right
    outline = s3d.poly(
        [
            (3.13, -length / 2),
            (right - end_r, -length / 2),
            s3d.arc(center=(right - end_r, -length / 2 + end_r), r=end_r, start=270, end=360),
            (right, length / 2 - end_r),
            s3d.arc(center=(right - end_r, length / 2 - end_r), r=end_r, start=0, end=90),
            (0.37, length / 2),
            (left + 3, 9),
            (left, 9),
            (left, 9 - bore_length),
            (left + 3, 9 - bore_length),
        ]
    )
    rail = s3d.extrude(name, outline, web, both=True)
    rail = edge_bore(rail, bore_d, bore_length, left - 4.74, 9)
    ridge = s3d.at(s3d.extrude("ridge", s3d.rect(ridge_w, length - 2 * end_r), ridge_h, both=True), x=ridge_x)
    rail = s3d.join(rail, ridge)
    tooth = rack_tooth(ridge_w, (h - ridge_h) / 2)
    teeth = s3d.at(tooth, on=s3d.grid(1, 4, 0, pitch).move(x=ridge_x, z=ridge_h / 2))
    rail = s3d.join(rail, teeth)
    return s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="z"))


def edge_bore(ob, d, length, x, y):
    return s3d.hole(ob, d, on=s3d.Frame((x, y, 0), normal=(0, 1, 0)), depth=length)


def rack_tooth(width, rise):
    profile = s3d.poly(
        [
            (-width, 0),
            s3d.spline([(-width, 0), (-width / 2 - rise / 2, rise / 2), (-width / 2, rise)], tangents=((1, 0), (1, 0))),
            (width / 2, rise),
            s3d.spline([(width / 2, rise), (width / 2 + rise / 2, rise / 2), (width, 0)], tangents=((1, 0), (1, 0))),
        ]
    )
    ob = s3d.extrude("tooth", profile, width, both=True)
    return s3d.at(ob, rx=90, rz=90)


def retaining_collar(name, outer_d=12.98, thickness=4.97, bore_d=6.03):
    body = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    s3d.hole(body, bore_d)
    groove_depth = 0.25
    groove_outer = 11.38
    groove_inner = 7.75
    tool_outer = s3d.extrude("groove_outer", s3d.circle(groove_outer), groove_depth, both=True)
    tool_inner = s3d.extrude("groove_inner", s3d.circle(groove_inner), groove_depth + 1, both=True)
    groove = s3d.cut(tool_outer, tool_inner)
    groove = s3d.at(groove, z=thickness / 2 - groove_depth / 2)
    other = s3d.transform(s3d.copy(groove), mirror="z")
    s3d.cut(body, groove, other)
    return s3d.at(body, rx=90)
