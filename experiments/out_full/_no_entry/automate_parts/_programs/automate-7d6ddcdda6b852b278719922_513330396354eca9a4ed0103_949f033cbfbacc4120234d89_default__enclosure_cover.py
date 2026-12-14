import math

import sand3d as s3d


def enclosure_cover_alone():
    b0 = enclosure_cover_body()
    return s3d.assembly("enclosure_cover_alone", b0)


def enclosure_cover_body():
    return s3d.group(
        "enclosure_cover_body",
        s3d.transform(enclosure_cover("enclosure_cover"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def enclosure_cover(
    name, w=54.2, d=39.2, h=20, wall=2, radius=3, land=6, land_height=13.9, bore=2.2, notch_width=3
):
    cover = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    cover = s3d.fillet(cover, radius, edges="top")
    cavity = s3d.at(s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall), h - wall), z=-h / 2)
    cover = s3d.cut(cover, cavity)
    cover = screw_lands(cover, w, d, h, wall, land, land_height, bore)
    cover = cable_slots(cover, w, h, wall, notch_width)
    return cover


def screw_lands(cover, w, d, h, wall, land, height, bore):
    frames = s3d.grid(2, 2, w - 2 * wall - land + wall, d - 2 * wall - land + wall)
    support = s3d.extrude("screw_land", s3d.rect(land + wall, land + wall, r=wall), height)
    supports = s3d.at(support, on=frames, z=h / 2 - wall - height)
    cover = s3d.join(cover, supports)
    holes = s3d.grid(
        2,
        2,
        w - 2 * (wall + land / 2 + 0.6),
        d - 2 * (wall + land / 2 + 0.6),
        on=s3d.Frame((0, 0, h / 2 - wall)),
    )
    return s3d.hole(cover, bore, on=holes, depth=12)


def cable_slots(cover, w, h, wall, width):
    profile = s3d.slot(2 * width, width)
    tool = s3d.extrude("cable_slot", profile, wall * 2, both=True)
    tool = s3d.at(tool, ry=90, x=-w / 2, z=-h / 2 + width / 2)
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(cover, tool, opposite)
