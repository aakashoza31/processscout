import math

import sand3d as s3d


def vent_grille_alone():
    b0 = vent_grille_body()
    return s3d.assembly("vent_grille_alone", b0)


def vent_grille_body():
    return s3d.group(
        "vent_grille_body",
        s3d.transform(vent_grille("vent_grille"), x=0, y=0, z=23.82, rx=0, ry=0, rz=0),
    )


def vent_grille(name, w=292.1, d=139.7, h=47.63, t=3.175, flange=23.81, pitch=12.7, slat_t=2.61):
    ow = w - 2 * flange
    od = d - 2 * (flange - t)
    iw = ow - 2 * t
    id = od - 2 * t
    top = h / 2
    rim = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=t * 2), t), z=top - t)
    s3d.pocket(rim, s3d.rect(iw, id), on=rim.face("top"))
    sleeve = s3d.at(s3d.extrude("sleeve", s3d.rect(ow, od, r=t * 2), h - t), z=-top)
    s3d.pocket(sleeve, s3d.rect(iw, id, r=t), on=sleeve.face("top"))
    s3d.join(rim, sleeve)
    add_louvers(rim, id, top, t, pitch, slat_t)
    divider = s3d.at(
        s3d.extrude("divider", s3d.rect(slat_t, id), h / 2 + t / 2),
        x=iw / 2 - pitch - slat_t * 2,
        z=-top,
    )
    s3d.join(rim, divider)
    return rim


def add_louvers(ob, span, top, t, pitch, thickness):
    drop = t * 3
    shift = drop / 2
    profile = s3d.poly(
        [(0, top - drop), (thickness, top - drop), (thickness + shift, top), (shift, top)]
    )
    blade = s3d.extrude("louver", profile, span, both=True)
    blade = s3d.at(blade, rx=90)
    half = s3d.at(blade, on=s3d.grid(9, 1, pitch, on=s3d.Frame((pitch * 5, 0, 0))))
    s3d.join(ob, half)
    opposite = s3d.transform(s3d.copy(ob), mirror="x")
    s3d.join(ob, opposite)
    center_profile = s3d.poly(
        [
            (-shift - thickness, top),
            (-thickness / 2, top - drop),
            (thickness / 2, top - drop),
            (shift + thickness, top),
            (shift, top),
            (0, top - drop + thickness),
            (-shift, top),
        ]
    )
    center = s3d.at(s3d.extrude("center_louver", center_profile, span, both=True), rx=90)
    s3d.join(ob, center)
