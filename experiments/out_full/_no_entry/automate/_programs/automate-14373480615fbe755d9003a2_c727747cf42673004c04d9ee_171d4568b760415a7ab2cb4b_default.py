import math
import sand3d as s3d


def sliding_vent():
    frame_ = frame_body()
    shutter = sliding_shutter(frame_, "shutter", x=-0.02, y=12.56, z=27.83, rx=-90)
    return s3d.assembly("sliding_vent", frame_, shutter)


def sliding_shutter(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shutter = s3d.at(shutter_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", shutter, frame, kind="prismatic", range=(-32.3, 0))
    return shutter


def frame_body():
    part_a_piece = s3d.transform(part_a("part_a_piece"), x=-0.02, y=-15.06, z=15.19)
    slide_stop_piece = s3d.transform(slide_stop("slide_stop_piece"), x=25.38, y=-11.41, z=28.5, rx=90, rz=90)
    return s3d.group("frame", part_a_piece, slide_stop_piece)


def shutter_body(name):
    shutter_piece = s3d.transform(damper_plate(f"{name}_piece"), x=0, y=12, z=3.56, rx=90)
    return s3d.group(name, shutter_piece)


def part_a(name, w=54.61, d=8.89, h=29.21, t=2.54, slope=4.33, bore=5.08, radius=14.2, blend=0.635):
    top = h / 2
    shoulder = 12.0
    outline = s3d.poly(
        [
            (-w / 2, top),
            (w / 2, top),
            (w / 2 - slope, -top + blend),
            (shoulder, -top + t),
            s3d.arc(center=(0, -top + radius), r=radius, start=308.8, end=231.2),
            (-shoulder, -top + t),
            (-w / 2 + slope, -top + blend),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, d), rx=90, y=d / 2)
    plate = return_cavity(plate, w, d, h, t, slope)
    plate = windows(plate, d, bore, blend)
    plate = s3d.soften(plate, blend)
    return s3d.transform(plate, y=0.2245, z=0.58)


def return_cavity(ob, w, d, h, t, slope):
    edge = w / 2 - slope / 2
    profile = s3d.poly(
        [
            (-slope, -d),
            (-slope, d / 2 - t),
            (edge - t * 3, d / 2 - t),
            (edge - t * 2, d / 2 - t),
            (edge - t * 4.5, -d / 2),
            (edge - t * 4.5, -d),
        ]
    )
    tool = s3d.at(s3d.extrude("back cavity", profile, h * 2, both=True), ry=8.5)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(ob, tool, twin)


def windows(ob, d, bore, blend):
    a = bore / 4
    upper = s3d.poly([(2 * a, 12.065), (13.3, 12.065), (12.0, 4.0)], fillet=blend)
    lower = s3d.poly([(a, 9.9), (a, 3.5), (10.8, 2.8)], fillet=blend)
    low_outer = s3d.poly([(3.5, -0.5), (11.3, -0.5), (10.0, -7.6)], fillet=blend)
    low_inner = s3d.poly([(a, -3.2), (a, -9.43), (9.0, -9.43)], fillet=blend)
    for profile in (upper, lower, low_outer, low_inner):
        tool = s3d.at(s3d.extrude("window", profile, d * 2, both=True), rx=90)
        twin = s3d.transform(s3d.copy(tool), mirror="x")
        ob = s3d.cut(ob, tool, twin)
    ob = s3d.hole(ob, bore, on=s3d.Frame(origin=(0, d / 2, 0), normal=(0, 1, 0)))
    return s3d.hole(ob, bore / 2, on=s3d.Frame(origin=(0, d / 2, 12.065), normal=(0, 1, 0)))


def slide_stop(name, length=2.54, width=3.003, height=3.81, nose_width=1.78, nose_length=0.254, roof_angle=10):
    radius = height / 2
    tangent_y = -radius * math.sin(math.radians(roof_angle))
    tangent_z = radius * math.cos(math.radians(roof_angle))
    edge_z = tangent_z + (-width / 2 - tangent_y) * math.tan(math.radians(roof_angle))
    roof = s3d.poly(
        [
            (-width / 2, -radius),
            (radius, -radius),
            (radius, 0),
            s3d.arc(center=(0, 0), r=radius, start=0, end=90 + roof_angle),
            (-width / 2, edge_z),
        ]
    )
    part = s3d.at(s3d.extrude(name, roof, length, both=True), rx=90, rz=90)
    plan = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2 - nose_length, -nose_width / 2),
            (length / 2, -nose_width / 2),
            (length / 2, nose_width / 2),
            (length / 2 - nose_length, nose_width / 2),
            (-length / 2, width / 2),
        ]
    )
    limit = s3d.extrude("plan_limit", plan, height, both=True)
    return s3d.intersect(part, limit)


def damper_plate(name, w=40.92, d=7.112, h=24, lip_d=1.27, lean=10, arc_angle=135, land=1.27):
    radius = lip_d / 2
    slope = math.tan(math.radians(lean))
    centre_x = (w / 2 - h / 2 * slope - radius / math.cos(math.radians(lean))) * math.cos(math.radians(lean))
    half = sloped_half(name, centre_x, d, h, radius, lean, arc_angle, land)
    other = s3d.transform(s3d.copy(half), mirror="x")
    plate = s3d.join(half, other)
    trim = s3d.extrude("end_planes", s3d.rect(w * 2, d * 2), h, both=True)
    return s3d.intersect(plate, trim)


def sloped_half(name, cx, d, h, r, lean, arc_angle, land):
    cy = d / 2 - r
    start = 90 - arc_angle
    tip_x = cx + r * math.cos(math.radians(start))
    tip_y = cy + r * math.sin(math.radians(start))
    knee_y = -d / 2 + land
    knee_x = tip_x - (tip_y - knee_y) / math.tan(math.radians(180 - arc_angle))
    profile = s3d.poly(
        [
            (-d, -d / 2),
            (knee_x, -d / 2),
            (knee_x, knee_y),
            (tip_x, tip_y),
            s3d.arc(center=(cx, cy), r=r, start=start, end=90),
            (-d, d / 2),
        ]
    )
    solid = s3d.extrude(name, profile, h * 2, both=True)
    return s3d.at(solid, ry=lean)
