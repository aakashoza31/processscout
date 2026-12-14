import math

import sand3d as s3d


def cage_alone():
    b0 = cage_body()
    return s3d.assembly("cage_alone", b0)


def cage_body():
    return s3d.group(
        "cage_body",
        s3d.transform(cage("cage"), x=0, y=0, z=16, rx=0, ry=0, rz=0),
    )


def cage(
    name,
    outer=91,
    inner=85,
    height=32,
    pitch=18.5,
    wall=3,
    base=3.5,
    web_t=5,
    hub_d=15,
    bore=10,
    pin=3,
    screw=3.5,
    boss=7.5,
    cy=-2.625,
    rail_length=55,
    rail_r=15,
    rail_y=61.87,
    depth=96.25,
):
    lower = annulus(name, outer, inner, base, -height / 2)
    upper = annulus("upper", outer, inner, wall, height / 2 - wall)
    inset = wall / 30
    post_profile = s3d.poly(
        [
            s3d.arc(r=outer / 2 - inset, start=75, end=105),
            s3d.arc(r=inner / 2 - inset, start=105, end=75),
        ]
    )
    post = s3d.at(s3d.extrude("post", post_profile, height - wall, both=True), y=cy)
    other = s3d.transform(s3d.copy(post), rz=180, y=2 * cy)
    s3d.at(lower, y=cy)
    s3d.at(upper, y=cy)
    spokes = bottom_spider(inner, base, height, cy)
    hub = s3d.at(s3d.extrude("hub", s3d.polygon(6, hub_d), 15), y=cy, z=-height / 2)
    mount = mounting_web(pitch, web_t, boss, screw, cy)
    pin_frames = s3d.ring(3, pitch, start=90).move(y=cy)
    pins = s3d.at(s3d.cylinder("pin", pin, 8.5), on=pin_frames, z=-height / 2 + base + pin / 2)
    feet = s3d.at(s3d.cylinder("pin foot", pin * 2, pin / 2), on=pin_frames, z=-height / 2 + base)
    s3d.join(lower, upper, post, other, spokes, hub, mount, pins, feet)
    s3d.hole(lower, bore, on=(0, cy))
    rail = front_rail(length=rail_length, r=rail_r, t=2, y=rail_y, z=0.25)
    limit = s3d.extrude("rail limits", s3d.rect(rail_length, depth), height, both=True)
    s3d.intersect(rail, limit)
    tab = s3d.at(
        s3d.extrude("rail support", s3d.rect(hub_d, wall * 3), 12, both=True),
        y=inner / 2 - cy,
        z=0.25,
    )
    s3d.hole(tab, rail_r * 2, on=s3d.Frame((0, rail_y, 0.25), normal=(1, 0, 0)))
    s3d.join(lower, tab, rail)
    return lower


def annulus(name, od, id, h, z):
    ob = s3d.extrude(name, s3d.circle(od), h)
    s3d.hole(ob, id)
    return s3d.at(ob, z=z)


def bottom_spider(d, t, h, cy):
    arm = s3d.at(s3d.extrude("spoke", s3d.rect(11, d / 2), t), y=d / 4, z=-h / 2)
    arms = s3d.at(arm, on=s3d.ring(3, 0, start=0))
    return s3d.transform(s3d.join(arms[0], arms[1:]), y=cy)


def mounting_web(r, t, boss, screw, cy):
    tip = r * math.sqrt(3) / 2
    profile = s3d.poly([(-tip, r / 2), (tip, r / 2), (0, -r)])
    ob = s3d.at(s3d.extrude("mount", s3d.offset(profile, 0.5), t), y=cy, z=-1)
    curve_center = r * 3
    curve_radius = curve_center - r / 2 + t / 2
    s3d.hole(ob, curve_radius * 2, on=s3d.ring(3, curve_center, start=90).move(y=cy))
    bridge = s3d.at(s3d.extrude("boss neck", s3d.rect(boss / 2, r), t), y=r / 2, z=-1)
    necks = s3d.at(bridge, on=s3d.ring(3, 0, start=-60).move(y=cy))
    bosses = s3d.at(s3d.cylinder("boss", boss, t), on=s3d.ring(3, r, start=30).move(y=cy), z=-1)
    s3d.join(ob, necks, bosses)
    s3d.hole(ob, screw, on=s3d.ring(3, r, start=30).move(y=cy))
    return ob


def front_rail(length, r, t, y, z):
    profile = s3d.poly(
        [
            s3d.arc(center=(y, z), r=r + t, start=150, end=210),
            s3d.arc(center=(y, z), r=r, start=210, end=150),
        ]
    )
    return s3d.at(s3d.extrude("rail", profile, length, both=True), rx=90, rz=90)
