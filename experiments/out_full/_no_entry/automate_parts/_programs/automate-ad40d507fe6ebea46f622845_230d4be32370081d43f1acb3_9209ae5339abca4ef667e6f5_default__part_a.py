import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=27.78, rx=0, ry=0, rz=0),
    )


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
            s3d.arc(
                center=(inner - dish_radius, front + dish_radius), r=dish_radius, start=0, end=-90
            ),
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
