import sand3d as s3d
import math


def wheel_assembly():
    part_a = part_a_body()
    hub = wheel_hub(part_a, "hub", x=-0.03, y=-9.54, z=27.74, rx=-90, ry=45)
    return s3d.assembly("wheel_assembly", part_a, hub, hub=hub)


def wheel_hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hub = s3d.at(hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hub, frame, kind="continuous")
    return hub


def part_a_body():
    piece = part_a("part_a_piece")
    piece = s3d.transform(piece, x=-0.03, y=-0.05, z=27.74, rx=90, ry=0, rz=90)
    return s3d.group("part_a_body", piece)


def hub_body(name):
    piece = shaft_mounting_hub(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=2.5, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def part_a(
    name,
    length=26.3,
    diameter=52.5,
    rim=1.85,
    groove=4.1,
    hub_x=-3.49,
    web=2,
    bore=4.5,
    bolt=4.2,
    pitch_radius=6.35,
    dish_radius=10,
    lip=0.6,
):
    r = diameter / 2
    left = hub_x - dish_radius + 1
    right = left + length
    barrel = r - web
    throat = barrel - dish_radius
    inner = barrel - web
    front = hub_x + web / 2
    outline = s3d.poly(
        [
            (bore / 2, hub_x - web / 2),
            (throat - web * 2, hub_x - web / 2),
            (throat - web * 2, hub_x - web / 2 - lip),
            (throat, hub_x - web / 2 - lip),
            s3d.spline(
                [
                    (throat, hub_x - web / 2 - lip),
                    (throat + 6, left + 5),
                    (barrel - 1, left + rim),
                    (barrel, left),
                ],
                tangents=((1, 0), (0, -1)),
            ),
            (r, left),
            (r, left + rim),
            (barrel, left + rim),
            (barrel, left + rim + groove),
            (barrel + 1, left + rim + groove),
            (barrel, left + rim + groove + web),
            (barrel, right - rim - groove - web),
            (barrel + 1, right - rim - groove),
            (barrel, right - rim - groove),
            (barrel, right - rim),
            (r, right - rim),
            (r, right),
            (barrel, right),
            s3d.arc(center=(barrel, right - web), r=web, start=90, end=180),
            (inner, front + dish_radius),
            s3d.arc(center=(inner - dish_radius, front + dish_radius), r=dish_radius, start=0, end=-90),
            (throat - web * 2, front),
            (throat - web * 2, front - lip),
            (bore / 2, front - lip),
        ]
    )
    wheel = s3d.revolve(name, outline)
    wheel = drill_web(wheel, bolt, pitch_radius)
    return s3d.at(wheel, ry=90)


def drill_web(wheel, diameter, radius):
    return s3d.hole(wheel, diameter, on=s3d.ring(4, radius))


def shaft_mounting_hub(name, d=19, t=5, bolt_d=2.26, bolt_r=6.35, center_d=4, cross_d=2.5, cross_depth=7.5):
    hub = s3d.at(s3d.extrude(name, s3d.circle(d), t, both=True), rx=90)
    front = s3d.Frame((0, -t / 2, 0), normal=(0, -1, 0))
    back = s3d.Frame((0, t / 2, 0), normal=(0, 1, 0))
    pattern_front = s3d.ring(4, bolt_r, start=45, on=front)
    pattern_back = s3d.ring(4, bolt_r, start=45, on=back)
    s3d.hole(hub, bolt_d, on=pattern_front, csk=(bolt_d + 1, 90))
    s3d.hole(hub, bolt_d, on=pattern_back, csk=(bolt_d + 1, 90))
    s3d.hole(hub, center_d, on=front, csk=(4.4, 90))
    s3d.hole(hub, center_d, on=back, csk=(4.4, 90))
    cross_tool = s3d.at(s3d.cylinder("cross bore", cross_d, cross_depth), z=d / 2)
    cross_tool = s3d.at(cross_tool, rx=180)
    return s3d.cut(hub, cross_tool)
