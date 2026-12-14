import math

import sand3d as s3d


def side_plate_alone():
    b0 = side_plate_body()
    return s3d.assembly("side_plate_alone", b0)


def side_plate_body():
    return s3d.group(
        "side_plate_body",
        s3d.transform(side_plate("side_plate"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def side_plate(name, w=150, t=6, h=40, skin=1.5, corner=7, pitch=40, rib_r=4.5, bore=10):
    outline = s3d.rect(w, h, r=corner)
    base = s3d.extrude(name, outline, skin)
    rim = s3d.extrude("rim", outline, t)
    s3d.pocket(
        rim,
        s3d.rect(w - 2 * skin, h - 2 * skin, r=corner - skin),
        depth=t - skin,
        on=rim.face("top"),
    )
    base = s3d.join(base, rim)
    top = h / 2 - t
    bottom = -h / 2 + corner
    half = (top - bottom) / math.sqrt(3)
    tri = s3d.poly([(-half, top), (half, top), (0, bottom)], fillet=rib_r)
    frames = s3d.grid(3, 1, pitch)
    base = s3d.join(base, s3d.at(s3d.extrude("triangle ribs", tri, t), on=frames))
    s3d.pocket(base, s3d.offset(tri, -skin), on=s3d.grid(3, 1, pitch).move(z=t))
    uptri = s3d.poly([(-half, -top + skin), (half, -top + skin), (0, -bottom + skin)], fillet=rib_r)
    base = s3d.join(base, s3d.at(s3d.extrude("upward ribs", uptri, t), on=s3d.grid(2, 1, pitch)))
    s3d.pocket(base, s3d.offset(uptri, -skin), on=s3d.grid(2, 1, pitch).move(z=t))
    end = end_opening(w / 2 - bore, bottom, rib_r, t)
    base = s3d.join(base, end, s3d.transform(s3d.copy(end), mirror="x"))
    cut_end = end_profile(w / 2 - bore, bottom, rib_r)
    s3d.pocket(base, s3d.offset(cut_end, -skin), on=s3d.Frame((0, 0, t)))
    s3d.pocket(base, s3d.mirror(s3d.offset(cut_end, -skin)), on=s3d.Frame((0, 0, t)))
    bosses = s3d.at(
        s3d.cylinder("boss", bore + 2 * skin, t),
        on=s3d.grid(2, 1, w - 2 * bore).move(y=h / 2 - bore),
    )
    base = s3d.join(base, bosses)
    s3d.hole(base, bore, depth=t - 1, on=s3d.grid(2, 1, w - 2 * bore).move(y=h / 2 - bore, z=t))
    return s3d.transform(s3d.at(base, rx=90, y=t / 2), mirror="y")


def end_profile(x, bottom, radius):
    return s3d.poly(
        [(x - 16, bottom), (x + 8, bottom), (x + 8, bottom + 12), (x - 4, bottom + 18)],
        fillet=radius,
    )


def end_opening(x, bottom, radius, depth):
    return s3d.extrude("end rib", end_profile(x, bottom, radius), depth)
