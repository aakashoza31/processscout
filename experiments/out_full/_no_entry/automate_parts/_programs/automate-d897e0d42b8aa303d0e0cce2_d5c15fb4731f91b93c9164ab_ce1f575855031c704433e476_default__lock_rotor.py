import math

import sand3d as s3d


def lock_rotor_alone():
    b0 = lock_rotor_body()
    return s3d.assembly("lock_rotor_alone", b0)


def lock_rotor_body():
    return s3d.group(
        "lock_rotor_body",
        s3d.transform(lock_rotor("lock_rotor"), x=0, y=0, z=32.47, rx=0, ry=0, rz=0),
    )


def lock_rotor(
    name,
    d=60,
    thickness=2,
    depth=35,
    opening=15,
    rail_outer=19,
    rail_step=11,
    collar_depth=8,
    bore=46,
    latch_d=50,
    lip_d=53,
    latch_depth=5.5,
    lip_depth=3,
    sector=20,
):
    back = depth / 2 - thickness
    plate = s3d.extrude(name, s3d.circle(d), thickness)
    plate = s3d.at(plate, y=depth / 2, rx=90)
    plate = square_opening(plate, opening)
    collar = s3d.extrude("collar", s3d.rect(rail_outer, rail_outer), collar_depth)
    collar = s3d.at(collar, y=back, rx=90)
    collar = square_opening(collar, opening)
    rail = corner_rail(rail_outer, opening, rail_step, depth - thickness, back)
    rails = s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="x"))
    rails = s3d.join(rails, s3d.transform(s3d.copy(rails), mirror="z"))
    latch = bayonet_latch(bore, latch_d, lip_d, latch_depth, lip_depth, back, sector)
    latches = s3d.at(latch, on=s3d.ring(4, 0, on=s3d.Frame(normal=(0, 1, 0))))
    return s3d.join(plate, collar, rails, latches)


def square_opening(ob, width):
    return s3d.pocket(ob, s3d.rect(width, width), on=ob.face("+Y"))


def corner_rail(outer, opening, step, length, back):
    a, b, c = outer / 2, opening / 2, step / 2
    outline = s3d.poly([(c, b), (b, b), (b, c), (a, c), (a, a), (c, a)])
    return s3d.at(s3d.extrude("rail", outline, length), y=back, rx=90)


def bayonet_latch(bore, diameter, lip, depth, lip_depth, back, sector):
    r, outer, tip = bore / 2, diameter / 2, lip / 2
    profile = s3d.poly(
        [
            (r, back - depth),
            (outer - (tip - outer), back - depth),
            (tip, back - lip_depth),
            (outer, back - lip_depth),
            (outer, back),
            (r, back),
        ]
    )
    latch = s3d.revolve("latch", profile, angle=sector)
    return s3d.at(latch, rz=-sector / 2)
