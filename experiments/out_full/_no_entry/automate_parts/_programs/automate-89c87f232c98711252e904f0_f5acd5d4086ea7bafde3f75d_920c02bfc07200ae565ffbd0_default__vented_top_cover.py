import math

import sand3d as s3d


def vented_top_cover_alone():
    b0 = vented_top_cover_body()
    return s3d.assembly("vented_top_cover_alone", b0)


def vented_top_cover_body():
    return s3d.group(
        "vented_top_cover_body",
        s3d.transform(vented_top_cover("vented_top_cover"), x=0, y=0, z=7.75, rx=0, ry=0, rz=0),
    )


def vented_top_cover(
    name,
    w=73.8,
    d=96.25,
    h=15.5,
    skin=2,
    body_w=62,
    end_y=42.47,
    ear_d=7.8,
    hole_d=3.8,
    cx=0.53,
    cy=13.45,
    skirt=12.5,
):
    bottom = -d / 2
    lid = s3d.at(
        s3d.extrude(name, s3d.rect(body_w, end_y - bottom), skin),
        y=(end_y + bottom) / 2,
        z=h / 2 - skin,
    )
    rails = s3d.at(
        s3d.extrude("side", s3d.rect(skin, end_y - bottom), skirt - skin),
        on=s3d.grid(2, 1, body_w - skin),
        y=(end_y + bottom) / 2,
        z=h / 2 - skirt,
    )
    back = s3d.at(
        s3d.extrude("end", s3d.rect(body_w, skin), skirt - skin),
        y=end_y - skin / 2,
        z=h / 2 - skirt,
    )
    lid = s3d.join(lid, rails, back)
    lid = mounts(lid, ear_d, hole_d, h, 33, -42.45, skirt)
    lid = mounts(lid, ear_d, hole_d, h, 25, 44.22, skirt)
    lid = rear_openings(lid, 14.7, 18, bottom, h, skin)
    lid = fan_vents(lid, cx, cy, skin, h)
    lid = s3d.hole(lid, 8, on=(cx, cy))
    lid = s3d.pocket(
        lid, s3d.rect(18, 2.6, r=0.5), on=s3d.Frame((cx - 17, cy - 19, h / 2)), depth=skin
    )
    lid = s3d.pocket(lid, s3d.rect(18, 2.6, r=0.5), on=s3d.Frame((cx, cy + 22, h / 2)), depth=skin)
    lid = side_vents(lid, 24.5, cy, skin, h)
    return lid


def mounts(ob, diameter, bore, height, x, y, skirt):
    bosses = s3d.at(
        s3d.extrude("mount", s3d.circle(diameter), skirt),
        on=s3d.grid(2, 1, 2 * x),
        y=y,
        z=height / 2 - skirt,
    )
    ob = s3d.join(ob, bosses)
    return s3d.hole(ob, bore, on=s3d.grid(2, 1, 2 * x).move(y=y))


def rear_openings(ob, width, length, y, height, t):
    frame = s3d.Frame((10.05, y + length / 2, 0))
    tool = s3d.extrude("opening", s3d.rect(width, length), height * 2, both=True)
    ob = s3d.cut(ob, s3d.at(tool, on=s3d.grid(2, 1, 18.1, on=frame)))
    ribs = s3d.at(
        s3d.extrude("rib", s3d.rect(t, length), height - t),
        on=s3d.grid(2, 1, 18.1, on=frame),
        x=-width / 2 - t / 2,
        z=-height / 2,
    )
    return s3d.join(ob, ribs)


def fan_vents(ob, x, y, t, h):
    frame = s3d.Frame((x, y, 0))
    for inner, outer in ((29.38, 32.835), (34.77, 38.11)):
        slot = s3d.revolve(
            "arc_vent",
            [(inner, h / 2 - t), (outer, h / 2 - t), (outer, h / 2), (inner, h / 2)],
            angle=40,
        )
        slot = s3d.at(slot, x=0, y=-22, rz=65)
        ob = s3d.cut(ob, s3d.at(slot, on=s3d.ring(3, 0, on=frame)))
    return ob


def side_vents(ob, x, y, t, h):
    frame = s3d.Frame((x, y - 6, h / 2))
    return s3d.pocket(ob, s3d.rect(2, 11.8), depth=t, on=s3d.grid(2, 4, 4, 13.2, on=frame))
