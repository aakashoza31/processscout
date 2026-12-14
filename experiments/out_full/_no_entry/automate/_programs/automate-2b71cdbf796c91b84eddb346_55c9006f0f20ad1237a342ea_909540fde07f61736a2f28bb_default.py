import math
import sand3d as s3d


def toy_car():
    main_chassis = main_chassis_body()
    front_axle = wheel_axle(main_chassis, "front_axle", x=-81.03, y=-38.11, z=17.69, rx=-90, ry=69.46)
    rear_axle = wheel_axle(main_chassis, "rear_axle", x=44.12, y=38.09, z=17.69, rx=90, ry=-89.52, piece_wheel_2_rz=180)
    return s3d.assembly("toy_car", main_chassis, front_axle, rear_axle)


def wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_wheel_2_rz=-90):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(axle_body(f"{name}", wheel_2_rz=piece_wheel_2_rz), on=frame)
    s3d.joint(f"{name}_spin", axle, frame, kind="continuous")
    return axle


def main_chassis_body():
    chassis_piece = s3d.transform(chassis("main_chassis_chassis"), x=-51.15, y=-0.01, z=35.19)
    bumper_piece = s3d.transform(bumper("main_chassis_bumper"), x=90.37, y=-0.01, z=18.33)
    hood_piece = s3d.transform(hood("main_chassis_hood"), x=48.05, y=-0.01, z=27.63)
    return s3d.group("main_chassis", chassis_piece, bumper_piece, hood_piece)


def axle_body(name, wheel_2_rz=-90):
    wheel_1 = s3d.transform(wheel(f"{name}_wheel_1"), z=4.74, rx=-90)
    rod = s3d.transform(axle_rod(f"{name}_axle_rod"), z=38.1, rx=90)
    wheel_2 = s3d.transform(wheel(f"{name}_wheel_2"), z=71.46, rx=90, rz=wheel_2_rz)
    return s3d.group(name, wheel_1, rod, wheel_2)


def chassis(name, w=101.3, d=77.37, h=41.56, floor=-21.31, deck=-2.26, wall=3.17, recess=12.7):
    base = chassis_pan(name, w, d, floor, deck)
    s3d.join(base, dorsal_fin(w, d, h, deck, floor))
    s3d.join(base, rear_wing(w, d, h, floor, deck, wall))
    front_recesses(base, w, d, floor, deck, recess, wall)
    return base


def chassis_pan(name, w, d, floor, deck):
    thick = deck - floor
    pan = s3d.loft(
        name,
        s3d.station(-w / 2, thick, d * 0.40, n=6),
        s3d.station(-w * 0.42, thick, d * 0.48, n=6),
        s3d.station(-w * 0.25, thick, d * 0.42, n=6),
        s3d.station(0, thick, d * 0.66, n=6),
        s3d.station(w * 0.26, thick, d * 0.98, n=6),
        s3d.station(w / 2, thick, d * 0.97, n=6),
    )
    return s3d.at(pan, ry=90, z=(floor + deck) / 2)


def dorsal_fin(w, d, h, deck, floor):
    fin = s3d.body(
        "fin",
        s3d.spline([(-w * 0.48, d * 0.04), (-w * 0.25, d * 0.11), (0, d * 0.22), (w * 0.315, d * 0.26)]),
        s3d.spline([(-w * 0.48, deck), (-w * 0.25, h * 0.24), (0, h * 0.46), (w * 0.315, h / 2)]),
        floor,
        n=1.5,
    )
    return s3d.at(fin, rz=-90)


def rear_wing(w, d, h, floor, deck, wall):
    top = h * 0.40
    post = s3d.at(s3d.box("post", wall, wall, top - floor - wall), x=-w / 2 + wall / 2, z=floor, y=d * 0.18)
    twin = s3d.transform(s3d.copy(post), mirror="y")
    bar = s3d.at(
        s3d.extrude("wing", s3d.rect(wall * 2, wall * 2, r=wall / 2), d * 0.44, both=True),
        rx=90,
        x=-w / 2 + wall,
        z=top - wall,
    )
    return s3d.join(post, twin, bar)


def front_recesses(base, w, d, floor, deck, recess, wall):
    face = s3d.Frame((w / 2, 0, (floor + deck) / 2), normal=(1, 0, 0))
    s3d.pocket(base, s3d.rect(recess, recess + wall, r=wall), on=s3d.grid(2, 1, d * 0.78, on=face), depth=recess)
    s3d.pocket(base, s3d.rect(wall * 3, wall * 2), depth=recess / 2, on=face)
    s3d.hole(base, wall, on=s3d.Frame((-w * 0.30, -d / 2, floor + wall), normal=(0, -1, 0)))


def bumper(name, width=12.7, length=76.2, height=8.89):
    wall = 2.54
    section = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, height / 2),
            (length / 2 - wall, height / 2),
            (length / 2 - wall, -height / 2 + wall),
            (-length / 2 + wall, -height / 2 + wall),
            (-length / 2 + wall, height / 2),
            (-length / 2, height / 2),
        ]
    )
    shape = s3d.extrude(name, section, width, both=True)
    return s3d.at(shape, rx=90, rz=90)


def wheel(
    name,
    outer_d=25.4,
    width=12.7,
    round_r=3.81,
    opening_d=13.33,
    hub_d=5.71,
    bore_d=3.17,
    web_depth=11.11,
    bevel_d=19.05,
):
    r = outer_d / 2
    shoulder = r - round_r
    half = width / 2
    front = web_depth - half
    bevel_inner = bevel_d / 2 - (half - front)
    profile = s3d.poly(
        [
            (0, -half),
            (shoulder, -half),
            s3d.arc(center=(shoulder, -half + round_r), r=round_r, start=270, end=360),
            (r, half - round_r),
            s3d.arc(center=(shoulder, half - round_r), r=round_r, start=0, end=90),
            (bevel_inner, front),
            (0, front),
        ]
    )
    result = s3d.revolve(name, profile)
    spoke_windows(result, opening_d / 2, hub_d / 2, width, bore_d / 2)
    s3d.hole(result, bore_d)
    return s3d.transform(s3d.at(result, rx=-90), mirror="z")


def spoke_windows(web, outer_r, inner_r, depth, edge):
    oa = math.degrees(math.asin(edge / outer_r))
    ia = math.degrees(math.asin(edge / inner_r))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=outer_r, start=90 + oa, end=180 - oa),
            (-math.sqrt(inner_r * inner_r - edge * edge), edge),
            s3d.arc(center=(0, 0), r=inner_r, start=180 - ia, end=90 + ia),
            (-edge, math.sqrt(outer_r * outer_r - edge * edge)),
        ]
    )
    s3d.pocket(web, outline, depth=depth, on=s3d.ring(5, 0, on=s3d.bbox(web, "+Z")))


def axle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.18), 76.2, both=True), rx=90)


def hood(name, w=103.41, d=25.4, h=19.05, radius=149.585, shoulder=5.08, tab=6.35, step=2.54, bore=3.17):
    left = -54.73
    bottom = -13.74
    cx = -16.84
    cz = -144.15
    right = left + w
    top = bottom + h
    outline = s3d.poly(
        [
            (left, bottom + tab),
            (left + tab, bottom + tab),
            (left + tab, bottom),
            (-22, bottom),
            s3d.spline([(-22, bottom), (-3.93, bottom + 1.3), (18, bottom + 1.3), (35.98, bottom)]),
            (35.98, bottom + step),
            (right, bottom + step),
            (right, top),
            (left + tab, top),
            (left + tab, top - tab),
            (left, top - tab),
        ]
    )
    blank = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    blank = trim_tongue(blank, left, bottom, tab, d, h)
    roof = rounded_roof(radius, d, shoulder, cx, cz, left)
    blank = s3d.intersect(blank, roof)
    return s3d.hole(blank, bore, on=s3d.Frame((-3.93, 0, -9.93), normal=(0, 1, 0)))


def trim_tongue(ob, left, bottom, tab, width, height):
    tool = s3d.at(
        s3d.extrude("tongue_sides", s3d.rect(tab, width / 2), height, both=True),
        x=left + tab / 2,
        y=width / 2,
        z=bottom + height / 2,
    )
    other = s3d.transform(s3d.copy(tool), mirror="y")
    return s3d.cut(ob, tool, other)


def rounded_roof(radius, width, fillet_r, x, z, left):
    roof = s3d.cylinder("roof", 2 * radius, width)
    roof = s3d.fillet(roof, fillet_r, edges="top bottom")
    roof = s3d.at(roof, rx=90, x=x, y=width / 2, z=z)
    roof = s3d.split(roof, s3d.Frame((x, 0, z), normal=(1, 0, 0)))
    allowance = width / 1000
    rear = s3d.extrude("rear_roof", s3d.rect(width + allowance, 2 * radius, r=fillet_r), x - left + allowance)
    rear = s3d.at(rear, rx=90, rz=90, x=left - allowance, z=z)
    return s3d.join(roof, rear)
