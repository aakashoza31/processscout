import sand3d as s3d
import math


def folding_mirror():
    bottom = bottom_body()
    mirror_lid = lid(bottom, "mirror_lid", x=10.38, y=17.15, z=2.37, ry=90)
    return s3d.assembly("folding_mirror", bottom, mirror_lid)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mirror_lid = s3d.at(mirror_lid_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", mirror_lid, frame, kind="continuous")
    return mirror_lid


def bottom_body():
    bottom_piece = s3d.transform(bottom("bottom_piece"), x=-0.02, y=3.04, z=2.37, rx=180, ry=0, rz=180)
    hinge_pin_piece = s3d.transform(hinge_pin("hinge_pin_piece"), x=-0.03, y=17.15, z=2.37, rx=0, ry=0, rz=0)
    return s3d.group("bottom_body", bottom_piece, hinge_pin_piece)


def mirror_lid_body(name):
    mirror_piece = s3d.transform(mirror(f"{name}_mirror"), x=-1.81, y=-16.95, z=-10.42, rx=0, ry=90, rz=0)
    top_piece = s3d.transform(top(f"{name}_top"), x=-0.15, y=-17.13, z=-10.42, rx=0, ry=90, rz=0)
    return s3d.group(name, mirror_piece, top_piece)


def mirror(name):
    return s3d.extrude(name, s3d.rect(19.05, 30.12), 0.9, both=True)


def bottom(
    name,
    w=21.34,
    d=32.25,
    t=1.9,
    hinge_d=4.3,
    hinge_l=8.25,
    bore_d=2.03,
    hinge_y=14.11,
    corner_r=3.175,
):
    rear_y = hinge_y + hinge_d / 2 - d
    leaf_depth = d - hinge_d
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, leaf_depth, r=corner_r), t), y=rear_y + leaf_depth / 2)
    hinge = hinge_knuckle(hinge_d, hinge_l, bore_d, hinge_y)
    return s3d.join(plate, hinge)


def hinge_knuckle(d, length, bore, y):
    knuckle = s3d.extrude("knuckle", s3d.circle(d), length, both=True)
    knuckle = s3d.hole(knuckle, bore)
    return s3d.at(knuckle, ry=90, y=y)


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
    lid = s3d.pocket(lid, s3d.rect(notch, d), depth=plate_t + skirt, on=s3d.Frame((0, 14.21 + d / 2, top_z)))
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
    ob = s3d.at(s3d.extrude("hinge", s3d.circle(d), length, both=True), ry=90, x=(w + notch) / 4, y=y, z=z)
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


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(1.88), 20.83, both=True), ry=90)
