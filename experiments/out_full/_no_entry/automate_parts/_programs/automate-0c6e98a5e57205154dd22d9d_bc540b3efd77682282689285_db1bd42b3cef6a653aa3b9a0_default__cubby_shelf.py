import math

import sand3d as s3d


def cubby_shelf_alone():
    b0 = cubby_shelf_body()
    return s3d.assembly("cubby_shelf_alone", b0)


def cubby_shelf_body():
    return s3d.group(
        "cubby_shelf_body",
        s3d.transform(cubby_shelf("cubby_shelf"), x=0, y=0, z=1160, rx=0, ry=0, rz=0),
    )


def cubby_shelf(
    name,
    width=2478,
    depth=400,
    height=2320,
    wall=19,
    shelf=22,
    plinth=70,
    narrow=403,
    bay=660,
    lower_clear=282,
    side_clear=400,
    upper_clear=330,
):
    low = -height / 2
    inner_left = -width / 2 + wall
    divider_x = inner_left + narrow + wall / 2
    bottom_z = low + plinth + lower_clear
    upper_z = bottom_z + 3 * (side_clear + shelf)
    middle_z = upper_z + shelf + upper_clear
    body = panel(name, wall, depth, height, -(width - wall) / 2, low)
    twin = s3d.transform(s3d.copy(body), mirror="x")
    base = panel("plinth", width, depth, plinth, 0, low)
    cap = panel("cap", width, depth, wall, 0, height / 2 - wall)
    bottom = panel("lower shelf", width - 2 * wall, depth, shelf, 0, bottom_z)
    upper = panel("upper shelf", width - 2 * wall, depth, shelf, 0, upper_z)
    middle = panel("middle shelf", width - 2 * wall, depth, shelf, 0, middle_z)
    spine = panel(
        "spine", wall, depth, height / 2 - wall - (bottom_z + shelf), divider_x, bottom_z + shelf
    )
    ledge = panel(
        "side shelf", narrow, depth, shelf, inner_left + narrow / 2, bottom_z + side_clear + shelf
    )
    ledge2 = s3d.transform(s3d.copy(ledge), z=side_clear + shelf)
    frames = s3d.grid(2, 1, bay + wall).move(x=divider_x + 1.5 * (bay + wall))
    top_dividers = s3d.at(
        s3d.extrude("top dividers", s3d.rect(wall, depth), height / 2 - wall - (upper_z + shelf)),
        on=frames,
        z=upper_z + shelf,
    )
    bottom_frames = s3d.grid(3, 1, bay + wall).move(x=divider_x + bay + wall)
    feet = s3d.at(
        s3d.extrude("bottom dividers", s3d.rect(wall, depth), lower_clear - shelf),
        on=bottom_frames,
        z=low + plinth + shelf,
    )
    return s3d.join(
        body, twin, base, cap, bottom, upper, middle, spine, ledge, ledge2, top_dividers, feet
    )


def panel(name, width, depth, height, x, z):
    return s3d.at(s3d.extrude(name, s3d.rect(width, depth), height), x=x, z=z)
