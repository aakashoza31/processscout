import math

import sand3d as s3d


def guide_rod_bracket_alone():
    b0 = guide_rod_bracket_body()
    return s3d.assembly("guide_rod_bracket_alone", b0)


def guide_rod_bracket_body():
    return s3d.group(
        "guide_rod_bracket_body",
        s3d.transform(guide_rod_bracket("guide_rod_bracket"), x=0, y=0, z=15.04, rx=0, ry=0, rz=0),
    )


def guide_rod_bracket(
    name,
    hub_d=36,
    end_d=21,
    lug_d=15,
    pitch=80,
    height=30,
    plate=5,
    lug_h=12,
    rib=6,
    bore=16,
    small_bore=10.2,
    rounding=3,
    screw=6,
    nut=11.55,
):
    x = 15.39 - hub_d / 2
    top = 15.045
    bottom = top - height
    outline = wing_profile(hub_d / 2, lug_d / 2, pitch / 2)
    plate_ob = s3d.at(s3d.extrude(name, outline, plate), x=x, z=top - plate)
    hub = s3d.at(s3d.cylinder("hub", hub_d, height), x=x, z=bottom)
    s3d.fillet(hub, rounding, edges="bottom")
    end = s3d.at(s3d.cylinder("boss", end_d, height), x=x + hub_d / 2, z=bottom)
    s3d.fillet(end, rounding, edges="bottom")
    lug = s3d.at(s3d.cylinder("lug", lug_d, lug_h), x=x, y=pitch / 2, z=top - lug_h)
    twin = s3d.transform(s3d.copy(lug), mirror="y")
    cone_height = (66 - hub_d) / 2 / math.tan(math.radians(43.15))
    support = s3d.at(s3d.cone("rib", hub_d, cone_height, d2=66), x=x, z=bottom + rounding)
    clip = s3d.at(s3d.box("rib width", rib, pitch + lug_d, height), x=x, z=bottom)
    support = s3d.intersect(support, clip)
    s3d.join(plate_ob, hub, end, lug, twin, support)
    s3d.fillet(plate_ob, rounding, edges="rib")
    drill_bores(plate_ob, x, hub_d / 2, bore, small_bore, screw, nut, pitch, top, plate, lug_h)
    return plate_ob


def wing_profile(radius, lug_radius, spacing):
    a = math.degrees(math.asin((radius - lug_radius) / spacing))
    c = math.cos(math.radians(a))
    q = math.sin(math.radians(a))
    return s3d.poly(
        [
            (radius * c, radius * q),
            (lug_radius * c, spacing + lug_radius * q),
            s3d.arc(center=(0, spacing), r=lug_radius, start=a, end=180 - a),
            (-radius * c, radius * q),
            s3d.arc(center=(0, 0), r=radius, start=180 - a, end=180 + a),
            (-lug_radius * c, -spacing - lug_radius * q),
            s3d.arc(center=(0, -spacing), r=lug_radius, start=180 + a, end=360 - a),
            (radius * c, -radius * q),
            s3d.arc(center=(0, 0), r=radius, start=-a, end=a),
        ]
    )


def drill_bores(ob, x, offset, bore, small_bore, screw, nut, pitch, top, plate, lug_h):
    s3d.hole(ob, bore, on=(x, 0))
    s3d.hole(ob, small_bore, on=(x + offset, 0))
    s3d.hole(ob, bore, on=s3d.Frame((x + offset, 0, top)), depth=plate * 2)
    s3d.hole(ob, screw, on=s3d.grid(1, 2, 0, pitch).move(x=x))
    s3d.pocket(
        ob,
        s3d.polygon(6, nut),
        depth=lug_h - 8,
        on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, 0, top - lug_h), normal=(0, 0, -1))),
    )
