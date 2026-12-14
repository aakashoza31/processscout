import math

import sand3d as s3d


def enclosure_cover_alone():
    b0 = enclosure_cover_body()
    return s3d.assembly("enclosure_cover_alone", b0)


def enclosure_cover_body():
    return s3d.group(
        "enclosure_cover_body",
        s3d.transform(enclosure_cover("enclosure_cover"), x=0, y=0, z=26, rx=0, ry=0, rz=0),
    )


def enclosure_cover(name, w=103, d=83, h=52):
    wall = 3
    flange_h = 8
    roof = 3
    body_w = w - 5
    body_d = d - 5
    outer = s3d.extrude(name, s3d.rect(body_w, body_d, r=4), h - flange_h, both=True)
    outer = s3d.at(outer, z=flange_h / 2)
    flange = s3d.extrude("flange", s3d.rect(w, d, r=5), flange_h, both=True)
    flange = s3d.at(flange, z=-h / 2 + flange_h / 2)
    cover = s3d.join(outer, flange)
    inner = s3d.extrude(
        "cavity", s3d.rect(body_w - 2 * wall, body_d - 2 * wall, r=2), h - roof, both=True
    )
    inner = s3d.at(inner, z=-roof / 2)
    cover = s3d.cut(cover, inner)
    notch = s3d.extrude("notch", s3d.rect(12, 12), flange_h, both=True)
    notch = s3d.at(notch, x=-body_w / 2, y=-d / 2 + 2, z=-h / 2 + flange_h / 2)
    cover = s3d.cut(cover, notch)
    s3d.hole(
        cover,
        10,
        depth=wall,
        on=[
            s3d.Frame((0, -body_d / 2, -12.42), normal=(0, -1, 0)),
            s3d.Frame((0, body_d / 2, -12.42), normal=(0, 1, 0)),
        ],
    )
    return cover
