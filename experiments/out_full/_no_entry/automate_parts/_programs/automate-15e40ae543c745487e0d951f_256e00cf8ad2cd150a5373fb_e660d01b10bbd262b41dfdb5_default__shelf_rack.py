import math

import sand3d as s3d


def shelf_rack_alone():
    b0 = shelf_rack_body()
    return s3d.assembly("shelf_rack_alone", b0)


def shelf_rack_body():
    return s3d.group(
        "shelf_rack_body",
        s3d.transform(shelf_rack("shelf_rack"), x=0, y=0, z=40, rx=0, ry=0, rz=0),
    )


def shelf_rack(name, w=96, d=36, h=80, post=8, board=2, bearer=4, pitch=30, bottom=13, lip=3):
    end = s3d.at(end_frame(name, d, h, post), x=w / 2 - post / 2)
    rack = s3d.join(end, s3d.transform(s3d.copy(end), mirror="x"))
    levels = s3d.grid(
        1, 2, py=pitch, on=s3d.Frame((0, 0, -h / 2 + bottom + pitch / 2), normal=(0, -1, 0))
    )
    shelves = (
        s3d.at(
            s3d.extrude("shelf", s3d.rect(w - 2 * post, d), board),
            on=s3d.grid(2, px=pitch, on=s3d.Frame()).turn(ry=90),
        )
        if False
        else lower_shelves(w, d, post, board, bearer, pitch, -h / 2 + bottom)
    )
    rack = s3d.join(rack, shelves)
    top_z = h / 2 - lip - board
    top = shelf_board("top", w - 2 * post, d, board, lip, top_z)
    back = s3d.at(s3d.box("back_lip", w - 2 * post, d / 6, lip), y=d / 2 - d / 12, z=h / 2 - lip)
    return s3d.join(rack, top, back)


def end_frame(name, depth, height, width):
    leg = s3d.at(s3d.box(name, width, depth / 6, height), y=depth / 2 - depth / 12, z=-height / 2)
    opposite = s3d.transform(s3d.copy(leg), mirror="y")
    cross = s3d.at(s3d.box("cap", width, depth, width), z=height / 2 - width)
    return s3d.join(leg, opposite, cross)


def shelf_board(name, span, depth, thickness, support, z):
    plank = s3d.at(s3d.extrude(name, s3d.rect(span, depth), thickness), z=z)
    rail = s3d.at(
        s3d.box("bearer", support, depth, support), x=span / 2 - support / 2, z=z - support
    )
    return s3d.join(plank, rail, s3d.transform(s3d.copy(rail), mirror="x"))


def lower_shelves(width, depth, post, thickness, support, pitch, z):
    shelf = shelf_board("shelf", width - 2 * post, depth, thickness, support, 0)
    frames = s3d.grid(
        2, px=pitch, on=s3d.Frame((0, 0, z + pitch / 2), normal=(0, 1, 0), up=(1, 0, 0))
    )
    return s3d.at(shelf, on=frames, rx=90, rz=90)
