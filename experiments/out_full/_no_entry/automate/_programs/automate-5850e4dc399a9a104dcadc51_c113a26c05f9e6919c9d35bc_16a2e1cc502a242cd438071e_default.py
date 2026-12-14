import math
import sand3d as s3d


def yoyo():
    yoyo_half = yoyo_half_body()
    bearing_hub = hub(yoyo_half, "bearing_hub", x=2.4, z=36.2, rx=90, ry=-79.51, rz=-90)
    return s3d.assembly("yoyo", yoyo_half, bearing_hub, bearing_hub=bearing_hub)


def hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_hub = s3d.at(bearing_hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bearing_hub, frame, kind="continuous")
    return bearing_hub


def yoyo_half_body():
    weight_ring_1 = s3d.transform(weight_ring("weight_ring_1"), x=-18.3, y=0, z=36.2, rx=-9.45, ry=0, rz=0)
    response_pad_1 = s3d.transform(response_pad("response_pad_1"), x=-3.05, y=0, z=36.2, rx=-9.45, ry=0, rz=0)
    response_pad_2 = s3d.transform(response_pad("response_pad_2"), x=3.05, y=0, z=36.2, rx=-9.45, ry=0, rz=0)
    axle_piece = s3d.transform(axle("axle"), x=0, y=0, z=36.2, rx=80.55, ry=0, rz=0)
    yoyo_shell_1 = s3d.transform(yoyo_shell("yoyo_shell_1"), x=-11.95, y=0, z=36.2, rx=-9.45, ry=0, rz=0)
    weight_ring_2 = s3d.transform(weight_ring("weight_ring_2"), x=18.3, y=0, z=36.2, rx=9.45, ry=0, rz=180)
    yoyo_shell_2 = s3d.transform(yoyo_shell("yoyo_shell_2"), x=11.95, y=0, z=36.2, rx=9.45, ry=0, rz=180)
    return s3d.group(
        "yoyo_half_body",
        weight_ring_1,
        response_pad_1,
        response_pad_2,
        axle_piece,
        yoyo_shell_1,
        weight_ring_2,
        yoyo_shell_2,
    )


def bearing_hub_body(name):
    piece = s3d.transform(bearing(f"{name}_piece"), x=0, y=0, z=2.37, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def weight_ring(name, width=6, bore_d=52.8, outer_d=57.97):
    inner_r = bore_d / 2
    outer_r = outer_d / 2
    half_w = width / 2
    ring = s3d.revolve(name, [(outer_r, -half_w), (inner_r, half_w), (inner_r, -half_w)])
    return s3d.at(ring, ry=90)


def response_pad(name):
    ob = s3d.extrude(name, s3d.circle(19.0), 1.0, both=True)
    s3d.hole(ob, 14.0)
    return s3d.at(ob, ry=90)


def axle(name, length=8, diameter=4, tip_diameter=2.5, socket_depth=1.5, socket_flats=2):
    tip_length = (diameter - tip_diameter) / 2
    shaft_length = length - tip_length
    shaft = s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True)
    shaft = s3d.at(shaft, x=-tip_length / 2, ry=90)
    tip = s3d.cone("tip", diameter, tip_length, d2=tip_diameter)
    tip = s3d.at(tip, x=length / 2 - tip_length, ry=90)
    part = s3d.join(shaft, tip)
    return hex_socket(part, socket_flats, socket_depth)


def hex_socket(part, flats, depth):
    frame = s3d.bbox(part, "-X").turn(rz=15)
    return s3d.pocket(part, s3d.polygon(6, flats / math.cos(math.radians(30))), depth=depth, on=frame)


def bearing(name, length=4.75, outside=12.7, bore=6.35):
    body = s3d.extrude(name, s3d.circle(outside), length, both=True)
    body = s3d.hole(body, bore, depth=length)
    body = s3d.hole(body, 11.94, depth=0.38, on=[s3d.bbox(body, "+Z"), s3d.bbox(body, "-Z")])
    return s3d.at(body, ry=90)


def yoyo_shell(
    name,
    length=21.1,
    diameter=58.11,
    wall=2,
    lip=1.2,
    rim_d=52.8,
    seat_d=17,
    hub_d=19.1,
    boss_d=13.8,
    bore=4,
    shoulder=8.4,
    hub_end=9.55,
    seat_end=7.2,
):
    half = length / 2
    radius = diameter / 2
    rim = rim_d / 2
    hub = hub_d / 2
    boss = boss_d / 2
    seat = seat_d / 2
    boss_step = lip / 2
    nose = bore / 2 + lip
    meridian = [
        (radius - lip / 2, -half),
        (radius, -half + lip / 2),
        (radius, -half + lip),
        (rim, -half + lip),
        (rim, -3.35),
        (17.425, 2.5),
        (12.97, 5.93),
        (10.7, 9.4),
        (hub, hub_end),
        (hub, shoulder),
        (boss, shoulder),
        (boss, shoulder + lip),
        (boss - boss_step, shoulder + lip),
        (boss - boss_step, shoulder + boss_step),
        (bore, shoulder + boss_step),
        (bore, hub_end),
        (nose, hub_end),
        (nose, half),
        (bore / 2, half),
        (bore / 2, 7.75),
        (0, 6.4),
        (0, 5.9),
        (nose, seat_end),
        (5.775, seat_end),
        (5.775, seat_end + 0.5),
        (seat, seat_end),
        (seat, 4.45),
        (10.27, 4.45),
        (15.155, 2.53),
        (22.095, -2.05),
        (rim - wall, -3.75),
        (rim - wall, -half + wall),
        (rim - wall - 0.5, -half + lip + 0.5),
        (rim - wall - 0.5, -half + 1),
        (rim - wall + 0.5, -half),
    ]
    shell = s3d.revolve(name, s3d.poly(meridian))
    return s3d.at(shell, ry=90)
