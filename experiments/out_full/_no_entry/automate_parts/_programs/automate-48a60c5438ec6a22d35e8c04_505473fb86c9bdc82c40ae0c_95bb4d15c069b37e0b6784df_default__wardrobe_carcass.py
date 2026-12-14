import math

import sand3d as s3d


def wardrobe_carcass_alone():
    b0 = wardrobe_carcass_body()
    return s3d.assembly("wardrobe_carcass_alone", b0)


def wardrobe_carcass_body():
    return s3d.group(
        "wardrobe_carcass_body",
        s3d.transform(wardrobe_carcass("wardrobe_carcass"), x=0, y=0, z=1219.22, rx=0, ry=0, rz=0),
    )


def wardrobe_carcass(
    name,
    w=4622.85,
    d=758.85,
    h=2438.45,
    skin=0.0254,
    stile=88.9,
    board=19.05,
    head_depth=139.7,
    head_height=50.8,
    drop=63.5,
):
    carcass = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    carcass = s3d.shell(carcass, skin, open="-Y")
    head = s3d.at(
        s3d.extrude("head", s3d.rect(w, head_depth), head_height),
        y=-d / 2 + head_depth / 2,
        z=h / 2 - head_height,
    )
    lip = s3d.at(
        s3d.extrude("lip", s3d.rect(w, board), drop),
        y=-d / 2 + board * 1.5,
        z=h / 2 - head_height - drop,
    )
    post = s3d.at(
        s3d.extrude("stile", s3d.rect(stile, board), h - head_height),
        x=-w / 2 + stile / 2,
        y=-d / 2 + board * 1.5,
        z=-h / 2,
    )
    twin = s3d.transform(s3d.copy(post), mirror="x")
    return s3d.join(carcass, head, lip, post, twin)
