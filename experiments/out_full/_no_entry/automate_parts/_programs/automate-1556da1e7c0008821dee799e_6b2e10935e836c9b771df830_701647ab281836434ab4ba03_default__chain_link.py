import math

import sand3d as s3d


def chain_link_alone():
    b0 = chain_link_body()
    return s3d.assembly("chain_link_alone", b0)


def chain_link_body():
    return s3d.group(
        "chain_link_body",
        s3d.transform(chain_link("chain_link"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def chain_link(
    name,
    width=30,
    length=39.75,
    thickness=15,
    wall=2.4,
    step=2.6,
    web=3,
    top_web=2,
    bore=6,
    pin=5.9,
    rear_stop=4.875,
    front_start=-4.125,
    pin_length=0.8,
    socket_depth=0.9,
    bevel=0.5,
    root_radius=2,
):
    radius = thickness / 2
    end = length / 2 - radius
    inner_x = width / 2 - wall - step
    outer = side_plate(name, -end, rear_stop, radius, wall, False)
    outer = s3d.at(outer, x=width / 2 - wall)
    inner = side_plate("front", end, front_start, radius, wall, True)
    inner = s3d.at(inner, x=inner_x)
    bridge = s3d.at(
        s3d.extrude("step", s3d.rect(step + wall, rear_stop - front_start), thickness, both=True),
        x=width / 2 - (step + wall) / 2,
        y=(rear_stop + front_start) / 2,
    )
    half = s3d.join(outer, inner, bridge)
    half = end_bore(half, bore, inner_x + wall, end, socket_depth, bevel)
    boss = pivot_pin(pin, pin_length, bevel)
    boss = s3d.at(boss, ry=90, x=width / 2 - wall - pin_length, y=-end - bevel / 2)
    half = s3d.join(half, boss)
    twin = s3d.transform(s3d.copy(half), mirror="x")
    link = s3d.join(half, twin)
    lower = floor_web(inner_x, radius, web, root_radius, rear_stop - front_start)
    lower = s3d.at(lower, y=rear_stop)
    upper = s3d.at(
        s3d.box("upper_web", 2 * inner_x, -front_start - bevel / 4, top_web),
        y=(front_start - bevel / 4) / 2,
        z=radius - top_web,
    )
    return s3d.join(link, lower, upper)


def side_plate(name, centre, stop, radius, wall, full):
    if full:
        outline = s3d.poly(
            [
                (stop, -radius),
                (centre, -radius),
                s3d.arc(center=(centre, 0), r=radius, start=-90, end=90),
                (stop, radius),
            ]
        )
    else:
        outline = s3d.poly(
            [
                (centre - radius, -radius),
                (stop, -radius),
                (stop, radius),
                (centre, radius),
                s3d.arc(center=(centre, 0), r=radius, start=90, end=180),
            ]
        )
    return s3d.at(s3d.extrude(name, outline, wall), rx=90, rz=90)


def end_bore(ob, diameter, x, y, depth, bevel):
    return s3d.hole(
        ob,
        diameter,
        on=s3d.Frame((x, y, 0), normal=(1, 0, 0)),
        depth=depth,
        csk=(diameter + 2 * bevel, 90),
    )


def pivot_pin(diameter, length, bevel):
    ob = s3d.cylinder("pin", diameter, length)
    return s3d.chamfer(ob, bevel, edges="bottom")


def floor_web(half_width, radius, web, fillet_r, length):
    h = -radius + web
    outline = s3d.poly(
        [
            (-half_width, -radius),
            (half_width, -radius),
            (half_width, h + fillet_r),
            s3d.arc(center=(half_width - fillet_r, h + fillet_r), r=fillet_r, start=0, end=-90),
            (-half_width + fillet_r, h),
            s3d.arc(center=(-half_width + fillet_r, h + fillet_r), r=fillet_r, start=-90, end=-180),
        ]
    )
    return s3d.at(s3d.extrude("lower_web", outline, length), rx=90)
