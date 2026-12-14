import math

import sand3d as s3d


def shelving_carcass_alone():
    b0 = shelving_carcass_body()
    return s3d.assembly("shelving_carcass_alone", b0)


def shelving_carcass_body():
    return s3d.group(
        "shelving_carcass_body",
        s3d.transform(shelving_carcass("shelving_carcass"), x=0, y=0, z=862.5, rx=0, ry=0, rz=0),
    )


def shelving_carcass(
    name,
    w=1080,
    d=3415.14,
    h=1725,
    t=20,
    plinth=200,
    bay=640,
    end=130,
    shelf_low=-420.12,
    shelf_mid=42.75,
    rail_z=648.95,
    rail_x=15.32,
    rail_d=54.5,
    platform_h=170,
):
    base = panel(name, w, d, plinth, 0, 0, -h / 2 + plinth / 2)
    top = panel("top", w, d, t, 0, 0, h / 2 - t / 2)
    back = panel("back", 25, d, h, w / 2 - 25 / 2, 0, 0)
    left = panel("end", w, t, h, 0, -d / 2 + t / 2, 0)
    right = panel("end", w, end, h, 0, d / 2 - end / 2, 0)
    divider = panel("divider", w, t, h - plinth - t, 0, -d / 2 + bay, (plinth - t) / 2)
    divider2 = panel("divider", w, t, h - plinth - t, 0, -d / 2 + 2 * bay + t / 2, (plinth - t) / 2)
    base = s3d.join(base, top, back, left, right, divider, divider2)
    for height in (shelf_low, shelf_mid):
        shelf = panel("shelf", w, 2 * bay + t, t, 0, -d / 2 + bay + t / 2, height)
        base = s3d.join(base, shelf)
    rail = s3d.extrude("rail", s3d.circle(rail_d), bay - t, both=True)
    rail = s3d.at(rail, rx=90, on=s3d.grid(1, 2, 0, bay), x=rail_x, y=-d / 2 + bay, z=rail_z)
    platform = panel(
        "platform",
        w - 100,
        d - 2 * bay - end - 60,
        platform_h,
        -5,
        (2 * bay - end) / 2,
        -h / 2 + plinth + platform_h / 2,
    )
    return s3d.join(base, platform, rail)


def panel(name, w, d, h, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)
