import math

import sand3d as s3d


def trigger_lever_alone():
    b0 = trigger_lever_body()
    return s3d.assembly("trigger_lever_alone", b0)


def trigger_lever_body():
    return s3d.group(
        "trigger_lever_body",
        s3d.transform(trigger_lever("trigger_lever"), x=0, y=0, z=35.64, rx=0, ry=0, rz=0),
    )


def trigger_lever(
    name,
    width=39,
    length=206.35,
    height=71.28,
    thickness=5,
    base_length=150,
    arm_width=10,
    slope=50,
    stop_y=20.67,
    pivot_y=-41.83,
):
    bottom = -height / 2
    top = bottom + thickness
    start = length / 2 - base_length
    plate = s3d.at(
        s3d.box(name, width, base_length, thickness), y=(start + length / 2) / 2, z=bottom
    )
    boss = s3d.at(s3d.box("pivot_land", width, arm_width, thickness), y=pivot_y, z=top)
    s3d.join(plate, boss)
    arm = inclined_arm("arm", arm_width, thickness, start, bottom, height / 2, slope)
    stop = cross_stop("stop", width, arm_width, thickness / 2, stop_y, top)
    s3d.join(plate, arm, stop)
    s3d.hole(plate, thickness, on=s3d.Frame((width / 2, pivot_y, top), normal=(1, 0, 0)))
    rail = edge_rail(
        "rail", width, thickness, length / 2 - (stop_y + thickness / 2), stop_y + thickness / 2, top
    )
    s3d.join(plate, rail, s3d.transform(s3d.copy(rail), mirror="x"))
    return plate


def inclined_arm(name, width, thickness, start, bottom, high, angle):
    a = math.radians(angle)
    dy = thickness * math.sin(a)
    dz = thickness * math.cos(a)
    low_tip = high - dz
    tip_y = start - (low_tip - bottom) / math.tan(a)
    outline = s3d.poly(
        [(start, bottom), (tip_y, low_tip), (tip_y + dy, high), (start + dy, bottom + dz)]
    )
    arm = s3d.extrude(name, outline, width, both=True)
    return s3d.at(arm, rx=90, rz=90)


def cross_stop(name, width, depth, radius, center, base):
    zc = base + depth + radius * 1.584
    outline = s3d.poly(
        [
            (center - depth + radius, base),
            (center - depth + radius, zc - radius * 2),
            s3d.arc(center=(center, zc), r=radius, start=140, end=0),
            (center + radius, base),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)


def edge_rail(name, width, radius, length, start, base):
    x = width / 2 - radius
    outline = s3d.poly(
        [
            (x, base),
            s3d.arc(center=(x, base + radius), r=radius, start=270, end=360),
            (width / 2, base),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, length), y=start + length, rx=90)
