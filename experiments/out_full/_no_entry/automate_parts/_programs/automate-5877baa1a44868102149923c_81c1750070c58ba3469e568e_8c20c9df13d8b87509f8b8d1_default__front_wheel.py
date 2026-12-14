import math

import sand3d as s3d


def front_wheel_alone():
    b0 = front_wheel_body()
    return s3d.assembly("front_wheel_alone", b0)


def front_wheel_body():
    return s3d.group(
        "front_wheel_body",
        s3d.transform(front_wheel("front_wheel"), x=0, y=0, z=17.16, rx=0, ry=0, rz=0),
    )


def front_wheel(
    name,
    diameter=34.32,
    width=13.34,
    rim_width=4.48,
    recess_d=23.03,
    lip=0.51,
    hub_d=6.25,
    bore_d=3.38,
    boss_d=11.33,
    tip_d=4.8,
    hole_d=3.76,
    pitch_r=8.59,
    hole_phase=-4,
    rivet_d=0.65,
):
    front = width / 2 - 1.11
    back = front - rim_width
    web = rim_width - 2 * lip
    wheel = rounded_rim(name, diameter, recess_d, rim_width)
    s3d.at(wheel, rx=-90, y=back)
    plate = s3d.at(s3d.cylinder("web", recess_d + lip / 2, web), rx=-90, y=back + lip)
    s3d.join(wheel, plate)
    sleeve = s3d.at(s3d.cylinder("sleeve", hub_d, back + lip + width / 2), rx=-90, y=-width / 2)
    boss = s3d.at(s3d.cylinder("boss", boss_d, lip), rx=-90, y=front - lip)
    tip = s3d.at(s3d.cylinder("tip", tip_d, width / 2 - front), rx=-90, y=front)
    s3d.join(wheel, sleeve, boss, tip)
    perforate(wheel, hole_d, pitch_r, back + lip, web, hole_phase)
    s3d.hole(wheel, bore_d, depth=10.13, on=s3d.Frame((0, -width / 2, 0), normal=(0, -1, 0)))
    hub_rivets(wheel, rivet_d, (tip_d + boss_d) / 4, front, lip)
    return wheel


def rounded_rim(name, diameter, recess_d, width):
    radius = width / 2
    root = diameter / 2 - radius
    profile = s3d.poly(
        [
            (recess_d / 2, 0),
            (root, 0),
            s3d.arc(center=(root, radius), r=radius, start=270, end=450),
            (recess_d / 2, width),
        ]
    )
    return s3d.revolve(name, profile)


def perforate(wheel, diameter, radius, back, depth, phase):
    frames = s3d.ring(8, radius, start=phase, on=s3d.Frame((0, back + depth, 0), normal=(0, 1, 0)))
    s3d.hole(wheel, diameter, depth=depth, on=frames)


def hub_rivets(wheel, diameter, radius, front, height):
    frames = s3d.ring(8, radius, on=s3d.Frame((0, front, 0), normal=(0, 1, 0)))
    studs = s3d.at(s3d.cylinder("rivet", diameter, height), on=frames)
    s3d.join(wheel, studs)
