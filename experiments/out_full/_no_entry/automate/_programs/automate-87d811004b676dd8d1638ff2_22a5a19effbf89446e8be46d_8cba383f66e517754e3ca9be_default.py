import math
import sand3d as s3d


def hand_press():
    part_j = part_j_body()
    crank_assembly = crank_arm(part_j, "crank_assembly", x=-2.74, y=92.4, z=209.53, rx=-90, ry=-80)
    lever_assembly = hand_lever(crank_assembly, "lever_assembly", x=0.01, y=25.4, z=-144.45, rx=-90, ry=-78)
    return s3d.assembly("hand_press", part_j, crank_assembly, lever_assembly)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_assembly = s3d.at(crank_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", crank_assembly, frame, kind="continuous")
    return crank_assembly


def hand_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever_assembly = s3d.at(lever_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", lever_assembly, frame, kind="continuous")
    return lever_assembly


def part_j_body():
    bearing_block_piece = s3d.transform(bearing_block("bearing_block_piece"), x=-2.74, y=60.91, z=203.18)
    logo_medallion_1 = s3d.transform(logo_medallion("logo_medallion_1"), x=23.93, y=60.91, z=203.18, ry=90, rz=-90)
    part_j_piece = s3d.transform(part_j("part_j_piece"), x=-2.74, y=79.96, z=120.63)
    logo_medallion_2 = s3d.transform(logo_medallion("logo_medallion_2"), x=-29.41, y=60.91, z=203.18, ry=-90, rz=90)
    shaft_collar_piece = s3d.transform(shaft_collar("shaft_collar_piece"), x=-2.74, y=89.23, z=209.53)
    return s3d.group(
        "part_j_body", bearing_block_piece, logo_medallion_1, part_j_piece, logo_medallion_2, shaft_collar_piece
    )


def crank_assembly_body(name):
    crank_assembly_side_plate_1 = s3d.transform(
        side_plate(f"{name}_side_plate_1"), x=0, y=22.23, z=-131.75, rx=90, rz=90
    )
    crank_assembly_cross_shaft = s3d.transform(rod(f"{name}_cross_shaft", 19.05, 100), x=0, y=0, z=-50, rx=90)
    crank_assembly_side_plate_2 = s3d.transform(
        side_plate(f"{name}_side_plate_2"), x=0, y=-22.22, z=-131.75, rx=90, rz=90
    )
    crank_assembly_backing_plate = s3d.transform(
        backing_plate(f"{name}_backing_plate"), x=0, y=0, z=-103.17, rx=90, rz=90
    )
    return s3d.group(
        name,
        crank_assembly_side_plate_1,
        crank_assembly_cross_shaft,
        crank_assembly_side_plate_2,
        crank_assembly_backing_plate,
    )


def lever_assembly_body(name):
    lever_assembly_cam_linkage = s3d.transform(cam_linkage(f"{name}_cam_linkage"), x=1.99, y=-110.32, z=-25.4, rx=-90)
    lever_assembly_ball_knob = s3d.transform(ball_knob(f"{name}_ball_knob"), x=-0.15, y=-200.14, z=-27.1)
    lever_assembly_pivot_pin = s3d.transform(rod(f"{name}_pivot_pin", 12.7, 50.8), x=0, y=0, z=-25.4, rx=90)
    lever_assembly_operating_lever = s3d.transform(
        operating_lever(f"{name}_operating_lever"), x=0, y=126.35, z=-25.4, rx=-90
    )
    return s3d.group(
        name,
        lever_assembly_cam_linkage,
        lever_assembly_ball_knob,
        lever_assembly_pivot_pin,
        lever_assembly_operating_lever,
    )


def cam_linkage(
    name, w=38.1, d=25.4, h=159.4, shoulder=31.7, waist=-10, swell=-44.2, corner=6.35, top=81.27, cx=-1.994
):
    bottom = top - h
    body = s3d.loft(
        name,
        s3d.station(bottom, 2 * corner, d - 2 * corner, n=3),
        s3d.station(bottom + corner, 3 * corner, d, n=4),
        s3d.station(swell - corner, w - corner, d, n=4),
        s3d.station(swell, w, d, n=4),
        s3d.station(swell + corner, w - corner / 2, d, n=4),
        s3d.station(waist - corner, w - 3 * corner, d, n=4),
        s3d.station(waist, w - 3 * corner, d, n=4),
        s3d.station(0, w - 3 * corner, d, n=4),
        s3d.station(shoulder / 2, w - 2 * corner, d, n=4),
        s3d.station(shoulder, w, d, n=6),
        s3d.station(shoulder + 2 * corner, w, d, n=40),
        s3d.station(top, w, d, n=40),
    )
    trim = s3d.at(s3d.extrude("trim", s3d.rect(w, d), h, both=True), z=top - h / 2)
    body = s3d.intersect(body, trim)
    return s3d.at(body, x=cx)


def side_plate(name, thickness=6.35, width=50.8, height=101.6, bore_d=12.7):
    rise = width / 3**0.5
    low = rise
    high = height - rise
    outline = s3d.poly(
        [
            (-width / 2, low - height / 2),
            (-width / 2, high - height / 2),
            (width / 2, height / 2),
            (width / 2, -height / 2),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.hole(plate, bore_d, on=s3d.Frame(origin=(0, -12.7, -0.01), normal=(1, 0, 0), up=(0, 0, 1)))
    return plate


def ball_knob(name, diameter=25.4):
    return s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def bearing_block(name, w=50.8, d=63.5, h=88.9, bore_d=20.32, counter_d=25.4, bore_len=56.89):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(
        block, bore_d, on=s3d.local(block, 0, d / 2, 6.35, rx=-90), depth=bore_len, cbore=(counter_d, d / 2 - 26.67)
    )
    return block


def operating_lever(name, width=38.1, depth=25.4, height=310.79, shaft_d=38.1, shaft_len=238.13, bore_d=12.7):
    lug_h = height - shaft_len
    shaft_z = 29.98
    lug_center = -height / 2 + lug_h / 2
    lug = s3d.at(s3d.extrude(name, s3d.rect(width, depth), lug_h, both=True), z=lug_center)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), z=shaft_z - shaft_len / 2)
    s3d.join(lug, shaft)
    bore_frame = s3d.Frame((0, 0, -126.35), normal=(0, 1, 0))
    s3d.hole(lug, bore_d, on=bore_frame)
    s3d.fillet(lug, 6.35, edges="top")
    return lug


def logo_medallion(
    name,
    d=63.5,
    t=2.54,
    bore=55.1,
    left_outer=24.36,
    left_inner=18.95,
    right_inner=19.8,
    right_outer=25.55,
    tip_z=-27.27,
):
    disc = s3d.extrude(name, s3d.circle(d), t, both=True)
    r = bore / 2
    cut_segment(disc, r, left_outer, 180)
    cut_segment(disc, r, right_outer, 0)
    left = s3d.poly(
        [
            (-left_inner, 17.5),
            (-left_inner, -math.sqrt(r * r - left_inner * left_inner)),
            s3d.arc(
                center=(0, 0),
                r=r,
                start=180 + math.degrees(math.acos(left_inner / r)),
                end=270 - math.degrees(math.acos(-tip_z / r)),
            ),
            (-2.1, tip_z),
        ]
    )
    right = s3d.poly(
        [
            (right_inner, 17.5),
            (2.65, tip_z),
            s3d.arc(
                center=(0, 0),
                r=r,
                start=270 + math.degrees(math.acos(-tip_z / r)),
                end=360 - math.degrees(math.acos(right_inner / r)),
            ),
            (right_inner, 17.5),
        ]
    )
    top = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=r, start=54, end=124),
            (-10.96, 11),
            (-10.96, 19.2),
            (-7.2, 19.2),
            (0, 0.4),
            (7.4, 19.2),
            (11.32, 19.2),
            (11.32, 8.9),
        ]
    )
    middle = s3d.poly([(-8.54, 16.7), (-8.2, 4.5), (0.5, -18.5), (8.7, 2.5), (8.9, 16.7), (1.2, -3.4), (-1, -3.4)])
    for outline in (left, right, top, middle):
        s3d.pocket(disc, outline)
    return s3d.at(disc, rx=90)


def cut_segment(ob, r, x, angle):
    a = math.degrees(math.acos(x / r))
    profile = s3d.poly([s3d.arc(center=(0, 0), r=r, start=angle - a, end=angle + a)])
    return s3d.pocket(ob, profile)


def backing_plate(name):
    return s3d.extrude(name, s3d.rect(50.8, 6.35), 101.6, both=True)


def part_j(name, width=127, depth=101.6, height=76.2, wall=8.89, slope=0.48, window_base=-21.0):
    half_top = width / 2 - height * slope
    outline = s3d.poly(
        [(-width / 2, -height / 2), (width / 2, -height / 2), (half_top, height / 2), (-half_top, height / 2)]
    )
    frame = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    return open_frame(frame, width, depth, height, wall, slope, window_base)


def open_frame(frame, width, depth, height, wall, slope, window_base):
    lower = -height / 2 + wall
    upper = height / 2 - wall
    inset = wall * (1 + slope * slope) ** 0.5
    low_x = width / 2 - wall * slope - inset
    high_x = width / 2 - (height - wall) * slope - inset
    opening = s3d.poly([(-low_x, lower), (low_x, lower), (high_x, upper), (-high_x, upper)])
    tool = s3d.at(s3d.extrude("end opening", opening, depth * 2, both=True), rx=90)
    frame = s3d.cut(frame, tool)
    top_intercept = upper - slope * (width / 2 - (upper + height / 2) * slope)
    bottom_intercept = window_base - slope * (width / 2 - (window_base + height / 2) * slope)
    profile = s3d.poly(
        [
            (0, bottom_intercept),
            (width, bottom_intercept + slope * width),
            (width, top_intercept + slope * width),
            (0, top_intercept),
        ]
    )
    window_tool = s3d.at(s3d.extrude("side window", profile, depth - 2 * wall, both=True), rx=90)
    mirrored = s3d.transform(s3d.copy(window_tool), mirror="x")
    frame = s3d.cut(frame, window_tool, mirrored)
    bottom_tool = s3d.at(
        s3d.extrude("bottom opening", s3d.rect(width - 2 * wall, depth - 2 * wall), wall * 2, both=True), z=-height / 2
    )
    return s3d.cut(frame, bottom_tool)


def shaft_collar(name):
    ob = s3d.extrude(name, s3d.circle(24.89), 6.35, both=True)
    s3d.hole(ob, 19.05)
    return s3d.at(ob, rx=90)
