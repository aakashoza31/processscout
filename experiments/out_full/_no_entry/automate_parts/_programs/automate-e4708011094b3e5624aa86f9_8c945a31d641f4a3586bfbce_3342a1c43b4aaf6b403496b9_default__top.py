import math

import sand3d as s3d


def top_alone():
    b0 = top_body()
    return s3d.assembly("top_alone", b0)


def top_body():
    return s3d.group(
        "top_body",
        s3d.transform(top("top"), x=0, y=0, z=2.56, rx=0, ry=0, rz=0),
    )


def top(
    name,
    w=21.34,
    d=38.48,
    plate_t=1.11,
    skirt=1.27,
    corner=3.175,
    hinge_d=4.3,
    bore_d=2.03,
    hinge_y=17.13,
    hinge_z=0.15,
    notch=9.14,
    rear_band=4.32,
    ear_step=2.29,
):
    back = -19.2
    front = 15.35
    top_z = -0.1
    outline = s3d.poly(
        [
            (-w / 2, front),
            (-w / 2, back + corner),
            s3d.arc(center=(-w / 2 + corner, back + corner), r=corner, start=180, end=270),
            (w / 2 - corner, back),
            s3d.arc(center=(w / 2 - corner, back + corner), r=corner, start=270, end=360),
            (w / 2, front),
        ]
    )
    lid = s3d.at(s3d.extrude(name, outline, plate_t + skirt), z=top_z - plate_t - skirt)
    lid = underside(lid, w, back, front, plate_t, skirt, top_z, rear_band)
    lid = s3d.pocket(
        lid, s3d.rect(notch, d), depth=plate_t + skirt, on=s3d.Frame((0, 14.21 + d / 2, top_z))
    )
    barrel = hinge(w, notch, hinge_d, bore_d, hinge_y, hinge_z, ear_step, top_z - plate_t - skirt)
    return s3d.join(lid, barrel, s3d.transform(s3d.copy(barrel), mirror="x"))


def underside(ob, w, back, front, t, skirt, z, band):
    inner_back = back + band
    tool = s3d.at(
        s3d.extrude("recess", s3d.rect(w - 2 * (t - 0.09), front - inner_back), skirt),
        y=(front + inner_back) / 2,
        z=z - t - skirt,
    )
    return s3d.cut(ob, tool)


def hinge(w, notch, d, bore, y, z, step, bottom):
    length = (w - notch) / 2
    ob = s3d.at(
        s3d.extrude("hinge", s3d.circle(d), length, both=True), ry=90, x=(w + notch) / 4, y=y, z=z
    )
    foot = s3d.at(
        s3d.extrude("hinge foot", s3d.rect(length, d / 2), z - bottom),
        x=(w + notch) / 4,
        y=y - d / 4,
        z=bottom,
    )
    ob = s3d.join(ob, foot)
    ob = s3d.hole(ob, bore, on=s3d.Frame((w / 2, y, z), normal=(1, 0, 0)))
    ob = s3d.hole(ob, 5.76, depth=step, on=s3d.Frame((notch / 2, y, z), normal=(-1, 0, 0)))
    return ob
