import math
import sand3d as s3d


def rotary_bearing():
    bearing_base = bearing_base_body()
    rotating_housing = housing(bearing_base, "rotating_housing", x=700, y=250, z=666.8, rx=-90)
    return s3d.assembly("rotary_bearing", bearing_base, rotating_housing, rotating_housing=rotating_housing)


def housing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_housing = s3d.at(rotating_housing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_housing, frame, kind="continuous")
    return rotating_housing


def bearing_base_body():
    lower_housing_piece = s3d.transform(lower_housing("bearing_base_lower_housing"), x=0, y=0, z=333.38)
    outer_race_piece = s3d.transform(outer_race("bearing_base_outer_race"), x=0, y=-50, z=416.8)
    bearing_segment_piece = s3d.transform(bearing_segment("bearing_base_bearing_segment"), x=0, y=50, z=466.8)
    return s3d.group("bearing_base", lower_housing_piece, outer_race_piece, bearing_segment_piece)


def rotating_housing_body(name):
    upper_housing_piece = s3d.transform(upper_housing(f"{name}_upper_housing"), x=-700, y=-333.42, z=-250, rx=90)
    inner_race_piece = s3d.transform(inner_race(f"{name}_inner_race"), x=-700, y=-200, z=-300, rx=90)
    bearing_segment_piece = s3d.transform(
        bearing_segment(f"{name}_bearing_segment"), x=-700, y=-200, z=-200, rx=90, rz=180
    )
    return s3d.group(name, upper_housing_piece, inner_race_piece, bearing_segment_piece)


def upper_housing(name, w=1538.56, d=500, h=666.85):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    arch_tool = s3d.at(s3d.cylinder("arch_tool", 1000, d), rx=90, y=d / 2, z=-h / 2)
    body = s3d.cut(body, arch_tool)
    small_tool = s3d.at(s3d.cylinder("small_tool", 50, d), rx=90, x=700, y=d / 2, z=-h / 2)
    body = s3d.cut(body, small_tool)
    return body


def inner_race(name, width=1000, length=400, height=600, inner_d=900, end_d=783.55):
    outer_r = width / 2
    inner_r = inner_d / 2
    centre_z = height / 2 - outer_r
    tip_z = -height / 2
    tip_x = math.sqrt(inner_r**2 - (tip_z - centre_z) ** 2)
    outline = race_outline(outer_r, inner_r, centre_z, tip_x, tip_z, end_d / 2)
    race = s3d.extrude(name, outline, length, both=True)
    return s3d.at(race, rx=90)


def race_outline(outer_r, inner_r, centre_z, tip_x, tip_z, end_r):
    dx = tip_x - outer_r
    dz = tip_z - centre_z
    chord = math.hypot(dx, dz)
    rise = math.sqrt(end_r**2 - chord**2 / 4)
    cx = (outer_r + tip_x) / 2 + dz * rise / chord
    cz = (centre_z + tip_z) / 2 - dx * rise / chord
    a = math.degrees(math.atan2(centre_z - cz, outer_r - cx))
    b = math.degrees(math.atan2(tip_z - cz, tip_x - cx))
    tip_angle = math.degrees(math.atan2(tip_z - centre_z, tip_x))
    return s3d.poly(
        [
            s3d.arc(center=(0, centre_z), r=outer_r, start=0, end=180),
            s3d.arc(center=(-cx, cz), r=end_r, start=180 - a, end=180 - b),
            s3d.arc(center=(0, centre_z), r=inner_r, start=180 - tip_angle, end=tip_angle),
            s3d.arc(center=(cx, cz), r=end_r, start=b, end=a),
        ]
    )


def lower_housing(name, width=1538.56, depth=500, height=666.85):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    top_z = height / 2
    large_frame = s3d.Frame((0, depth / 2, top_z), normal=(0, 1, 0), up=(0, 0, 1))
    small_x = width / 2 - 69.0
    small_frame = s3d.Frame((small_x, depth / 2, top_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(body, 1000, on=large_frame)
    s3d.hole(body, 50, on=small_frame)
    return body


def outer_race(name, w=1000, d=400, h=500, bore_d=900, relief_d=783.55, relief_x=139.05, relief_z=402.33):
    outline = s3d.poly([(-w / 2, 0), s3d.arc(center=(0, 0), r=w / 2, start=180, end=360), (-w / 2, 0)])
    race = s3d.extrude(name, outline, d, both=True)
    race = race_bores(race, d, bore_d, relief_d, relief_x, relief_z - h / 2)
    return s3d.at(race, rx=90, z=h / 2)


def race_bores(race, depth, bore_d, relief_d, relief_x, relief_y):
    race = s3d.hole(race, bore_d)
    relief_frame = s3d.Frame((0, relief_y, depth / 2))
    return s3d.hole(race, relief_d, on=s3d.grid(2, 1, 2 * relief_x, on=relief_frame))


def bearing_segment(name, width=1000, depth=400, height=600, bore_d=900, end_d=783.55, end_x=139.05, end_z=152.33):
    center_z = width / 2 - height / 2
    outer_r = width / 2
    inner_r = bore_d / 2
    end_r = end_d / 2
    outer_a, outer_b = circle_meeting(outer_r, -end_x, -end_z, end_r)
    inner_a, inner_b = circle_meeting(inner_r, -end_x, -end_z, end_r)
    left_outer = outer_b
    left_inner = inner_b
    right_outer = (-left_outer[0], -left_outer[1])
    right_inner = (-left_inner[0], -left_inner[1])
    outline = s3d.poly(
        [
            left_outer,
            circular_run((0, 0), outer_r, left_outer, right_outer, True),
            circular_run((end_x, end_z), end_r, right_outer, right_inner, False),
            circular_run((0, 0), inner_r, right_inner, left_inner, False),
            circular_run((-end_x, -end_z), end_r, left_inner, left_outer, True),
        ]
    )
    part = s3d.extrude(name, outline, depth, both=True)
    return s3d.at(part, rx=90, z=center_z)


def circle_meeting(radius, x, y, end_radius):
    distance = math.hypot(x, y)
    along = (radius**2 - end_radius**2 + distance**2) / (2 * distance)
    across = math.sqrt(radius**2 - along**2)
    return (
        (along * x / distance - across * y / distance, along * y / distance + across * x / distance),
        (along * x / distance + across * y / distance, along * y / distance - across * x / distance),
    )


def circular_run(center, radius, start, end, forward):
    a = math.degrees(math.atan2(start[1] - center[1], start[0] - center[0]))
    b = math.degrees(math.atan2(end[1] - center[1], end[0] - center[0]))
    if forward:
        while b <= a:
            b += 360
    else:
        while b >= a:
            b -= 360
    return s3d.arc(center=center, r=radius, start=a, end=b)
