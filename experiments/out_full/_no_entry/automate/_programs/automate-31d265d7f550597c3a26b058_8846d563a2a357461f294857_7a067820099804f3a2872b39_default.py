import math
import sand3d as s3d


def bird_feeder():
    part_g = part_g_body()
    spacer_hub = hub(part_g, "spacer_hub", x=-119.86, y=17.61, z=202.19, rx=180)
    cover_plate_carrier = cover_plate(part_g, "cover_plate_carrier", x=-118.11, y=17.61, z=485.19, rx=180)
    feed_tube_carrier = spinning_carrier(part_g, "feed_tube_carrier", x=-119.86, y=17.61, z=452.19)
    hopper_carrier = hopper(cover_plate_carrier, "hopper_carrier", x=35.27, z=-1.5, rx=90)
    pipe_flange_carrier = spinning_carrier__(feed_tube_carrier, "pipe_flange_carrier", z=50, rx=180)
    ball_knob_carrier = spinning_carrier___(pipe_flange_carrier, "ball_knob_carrier", z=26.42, rx=180)
    return s3d.assembly(
        "bird_feeder",
        part_g,
        spacer_hub,
        cover_plate_carrier,
        feed_tube_carrier,
        hopper_carrier,
        pipe_flange_carrier,
        ball_knob_carrier,
    )


def hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer_hub = s3d.at(spacer_hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spacer_hub, frame, kind="continuous")
    return spacer_hub


def cover_plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_plate_carrier = s3d.at(cover_plate_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cover_plate_carrier, frame, kind="continuous")
    return cover_plate_carrier


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    feed_tube_carrier = s3d.at(feed_tube_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", feed_tube_carrier, frame, kind="continuous")
    return feed_tube_carrier


def hopper(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hopper_carrier = s3d.at(hopper_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hopper_carrier, frame, kind="continuous")
    return hopper_carrier


def spinning_carrier__(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pipe_flange_carrier = s3d.at(pipe_flange_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pipe_flange_carrier, frame, kind="continuous")
    return pipe_flange_carrier


def spinning_carrier___(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ball_knob_carrier = s3d.at(ball_knob_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", ball_knob_carrier, frame, kind="continuous")
    return ball_knob_carrier


def part_g_body():
    bearing_bracket_1 = s3d.transform(bearing_bracket("bearing_bracket_1"), x=-183.73, y=-108.35, z=211.14)
    square_cover_plate_1 = s3d.transform(square_cover_plate("square_cover_plate_1"), x=-106.93, y=66.69, z=129.57)
    bearing_bracket_2 = s3d.transform(bearing_bracket("bearing_bracket_2"), x=-106.73, y=66.69, z=115.32)
    feed_tube_1 = s3d.transform(feed_tube("feed_tube_1"), x=210.38, y=135.16, z=125.02)
    bearing_bracket_3 = s3d.transform(bearing_bracket("bearing_bracket_3"), x=-119.67, y=17.61, z=468.69)
    bearing_bracket_4 = s3d.transform(bearing_bracket("bearing_bracket_4"), x=-106.73, y=66.69, z=115.32)
    mounting_plate_piece = s3d.transform(mounting_plate("mounting_plate"), x=-119.86, y=17.61, z=214.69)
    return s3d.group(
        "part_g_body",
        bearing_bracket_1,
        square_cover_plate_1,
        bearing_bracket_2,
        feed_tube_1,
        bearing_bracket_3,
        bearing_bracket_4,
        mounting_plate_piece,
    )


def spacer_hub_body(name):
    spacer_hub_piece = s3d.transform(spacer_bushing(f"{name}_piece"), x=0, y=0, z=-6.6)
    return s3d.group(name, spacer_hub_piece)


def cover_plate_carrier_body(name):
    cover_plate_carrier_piece = s3d.transform(square_cover_plate(f"{name}_piece"), x=-0.01, y=0, z=-0.75)
    return s3d.group(name, cover_plate_carrier_piece)


def feed_tube_carrier_body(name):
    feed_tube_carrier_piece = s3d.transform(feed_tube(f"{name}_piece"), x=0, y=0, z=-125)
    return s3d.group(name, feed_tube_carrier_piece)


def hopper_carrier_body(name):
    hopper_carrier_piece = s3d.transform(feed_hopper(f"{name}_piece"), x=-34.55, y=-99.73, z=0, rx=90)
    return s3d.group(name, hopper_carrier_piece)


def pipe_flange_carrier_body(name):
    pipe_flange_carrier_piece = s3d.transform(pipe_flange(f"{name}_piece"), x=0, y=0, z=25, rx=180)
    return s3d.group(name, pipe_flange_carrier_piece)


def ball_knob_carrier_body(name):
    ball_knob_carrier_piece = s3d.transform(ball_knob(f"{name}_piece"), x=0, y=0, z=50)
    return s3d.group(name, ball_knob_carrier_piece)


def bearing_bracket(
    name,
    w=73.15,
    d=73.53,
    h=33,
    wall=1.5,
    top_width=70.54,
    bend_span=60.63,
    bend_axis=28.07,
    radius=3.8,
    top_bore=37,
    bottom_bore=20,
    shift=-0.19,
):
    floor = s3d.at(
        s3d.extrude(name, s3d.rect(2 * bend_axis, 2 * bend_axis), wall, both=True), x=shift, z=-(h - wall) / 2
    )
    s3d.hole(floor, bottom_bore)
    lid = s3d.at(s3d.extrude("lid", s3d.rect(top_width, top_width), wall, both=True), x=shift, z=(h - wall) / 2)
    s3d.hole(lid, top_bore)
    panels = []
    for turn in (0, 90, 180, 270):
        panel = folded_side("side", bend_axis, radius, wall, h, bend_span, top_width)
        panels.append(s3d.transform(panel, x=shift, rz=turn))
    bridge = s3d.extrude(
        "top_fold",
        s3d.poly(
            [
                (-top_width / 2, h / 2),
                (-top_width / 2, h / 2 - wall),
                (-top_width / 2 + radius, h / 2 - wall),
                (-top_width / 2 + radius, h / 2),
            ]
        ),
        top_width,
        both=True,
    )
    bridge = s3d.at(bridge, rx=90, x=shift)
    return s3d.join(floor, lid, panels, bridge)


def folded_side(name, axis, radius, wall, height, span, top_width):
    lower = -height / 2 + radius
    bend_profile = s3d.poly(
        [
            (axis, lower - radius),
            s3d.arc(center=(axis, lower), r=radius, start=270, end=350),
            (axis + (radius - wall) * 0.985, lower - (radius - wall) * 0.174),
            s3d.arc(center=(axis, lower), r=radius - wall, start=350, end=270),
        ]
    )
    bend = s3d.at(s3d.extrude(name, bend_profile, span, both=True), rx=90)
    bottom_z = lower - radius * 0.174
    bottom_x = axis + radius * 0.985
    top_z = height / 2 - wall
    top_x = bottom_x + (top_z - bottom_z) * 0.176
    sheet = s3d.loft(
        "wall",
        s3d.station(bottom_z, wall / 0.985, span, x=bottom_x - wall / 2 / 0.985, n=100),
        s3d.station(top_z, wall / 0.985, top_width, x=top_x - wall / 2 / 0.985, n=100),
    )
    return s3d.join(bend, sheet)


def ball_knob(name, d=60, stem_d=20, tip_d=10, mid_d=17.27):
    ball = s3d.at(s3d.sphere(name + "_ball", d), z=-d / 6)
    stem = s3d.revolve(
        name,
        [
            (0, -50),
            (tip_d / 2, -50),
            (tip_d / 2, -49),
            (tip_d / 2 + 1, -48),
            (mid_d / 2, -48),
            (mid_d / 2, -45),
            (stem_d / 2, -40),
            (stem_d / 2, -20),
            (11.895, -17),
            (18.03, -4),
            (0, -4),
        ],
    )
    return s3d.join(stem, ball)


def square_cover_plate(name, width=70.56, depth=70.55, thickness=1.5, bore_d=37):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, on=(0.01, 0))
    return plate


def pipe_flange(
    name,
    height=50,
    bore=31.55,
    upper_bore=36.8,
    shaft=41.8,
    flange=56,
    lower_d=36.55,
    wall=2.5,
    step_z=2.74,
    flange_z=14.58,
    flange_t=2.02,
    cup_z=-5.58,
    tip_d=11.86,
    inner_tip_d=8.75,
    cone_angle=26.3,
    shoulder_angle=59.62,
):
    inside = bore / 2
    outside = lower_d / 2
    centre_r = inside - wall
    bottom = -height / 2
    inner_bottom = bottom + wall
    a = math.radians(shoulder_angle)
    slope = math.tan(math.radians(cone_angle))
    shoulder_slope = math.tan(a)
    outer_r = centre_r + 2 * wall * math.cos(a)
    outer_z = cup_z - 2 * wall * math.sin(a)
    inner_r = centre_r + wall * math.cos(a)
    inner_z = cup_z - wall * math.sin(a)
    outer_join_z = (outer_r - tip_d / 2 + slope * bottom - shoulder_slope * outer_z) / (slope - shoulder_slope)
    inner_join_z = (inner_r - inner_tip_d / 2 + slope * inner_bottom - shoulder_slope * inner_z) / (
        slope - shoulder_slope
    )
    outer_join_r = tip_d / 2 + slope * (outer_join_z - bottom)
    inner_join_r = inner_tip_d / 2 + slope * (inner_join_z - inner_bottom)
    outline = s3d.poly(
        [
            (0, bottom),
            (tip_d / 2, bottom),
            (outer_join_r, outer_join_z),
            (outer_r, outer_z),
            s3d.arc(center=(centre_r, cup_z), r=2 * wall, start=-shoulder_angle, end=0),
            (outside, step_z - wall),
            (shaft / 2, step_z - wall),
            (shaft / 2, flange_z),
            (flange / 2, flange_z),
            (flange / 2, flange_z + flange_t),
            (shaft / 2, flange_z + flange_t),
            (shaft / 2, height / 2),
            (upper_bore / 2, height / 2),
            (upper_bore / 2, step_z),
            (inside, step_z),
            (inside, cup_z),
            s3d.arc(center=(centre_r, cup_z), r=wall, start=0, end=-shoulder_angle),
            (inner_join_r, inner_join_z),
            (inner_tip_d / 2, inner_bottom),
            (0, inner_bottom),
        ]
    )
    return s3d.revolve(name, outline)


def feed_hopper(name, height=200.5, width=142.59, depth=144.06, wall=1.5, slope=10):
    inset = height * math.tan(math.radians(slope))
    length = height / math.cos(math.radians(slope))
    side = hopper_panel(name, width, length, inset, wall)
    side = s3d.transform(side, y=(depth - inset - wall) / 2, rx=90 - slope)
    twin = s3d.transform(s3d.copy(side), mirror="y")
    back = hopper_panel(name + " back", depth, length, inset, wall)
    back = s3d.transform(back, x=(width - inset - wall) / 2, rx=90 - slope, rz=-90)
    return s3d.join(side, twin, back)


def hopper_panel(name, span, length, inset, wall):
    outline = s3d.poly(
        [
            (-span / 2, length / 2),
            (span / 2, length / 2),
            (span / 2 - inset, -length / 2),
            (-span / 2 + inset, -length / 2),
        ]
    )
    return s3d.extrude(name, outline, wall, both=True)


def feed_tube(name):
    ob = s3d.extrude(name, s3d.circle(20.0), 250.0, both=True)
    s3d.hole(ob, 18.0)
    return s3d.at(ob)


def spacer_bushing(name):
    return s3d.at(s3d.extrude(name, s3d.circle(15.56), 13.2, both=True))


def mounting_plate(name, width=150, depth=150, thickness=25, bore_d=20):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d)
    return plate
