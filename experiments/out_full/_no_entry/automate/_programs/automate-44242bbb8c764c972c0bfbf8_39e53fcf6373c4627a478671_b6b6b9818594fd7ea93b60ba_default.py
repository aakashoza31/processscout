import math

import sand3d as s3d


def roller_cage():
    roller_carrier = roller_carrier_body()
    roller_mount = mount(roller_carrier, "roller_mount", x=-5.83, y=14.75, z=5.97)
    return s3d.assembly("roller_cage", roller_carrier, roller_mount)


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller = s3d.at(roller_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", roller, frame, kind="prismatic", range=(-6, 22))
    s3d.joint(f"{name}_spin", roller, frame, kind="continuous")
    return roller


def roller_carrier_body():
    roller_2 = s3d.transform(roller("roller_carrier_roller_2"), x=19.25, y=-5.2, z=7.97, rx=180, rz=60)
    cage_piece = s3d.transform(cage("roller_carrier_cage"), x=-0.01, y=-0.02, z=15.97, rz=21.5)
    roller_3 = s3d.transform(roller("roller_carrier_roller_3"), x=-10.57, y=-16.94, z=7.97, rx=180, rz=-60)
    return s3d.group("roller_carrier", roller_2, cage_piece, roller_3)


def roller_mount_body(name):
    piece = s3d.transform(roller(f"{name}_piece"), z=2, rx=180, rz=180)
    return s3d.group(name, piece)


def roller(name, diameter=14.8, height=4, bore=2, inner=6.4, counter=8, cone_angle=25):
    radius_top = diameter / 2
    radius_bottom = radius_top - height * math.tan(math.radians(cone_angle))
    body = s3d.revolve(
        name, [(0, -height / 2), (radius_bottom, -height / 2), (radius_top, height / 2), (0, height / 2)]
    )
    stepped_bore(body, inner, counter, height)
    cross_bore(body, bore)
    return body


def stepped_bore(body, inner, counter, height):
    s3d.hole(body, counter, depth=height - height / 4, on=s3d.bbox(body, "+Z"))
    s3d.hole(body, inner, on=s3d.bbox(body, "+Z"))


def cross_bore(body, diameter):
    s3d.hole(body, diameter, on=s3d.bbox(body, "+X"))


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
        [s3d.arc(r=outer / 2 - inset, start=75, end=105), s3d.arc(r=inner / 2 - inset, start=105, end=75)]
    )
    post = s3d.at(s3d.extrude("post", post_profile, height - wall, both=True), y=cy)
    other = s3d.transform(s3d.copy(post), rz=180, y=2 * cy)
    s3d.at(lower, y=cy)
    s3d.at(upper, y=cy)
    spokes = bottom_spider(inner, base, height, cy)
    hub = s3d.at(s3d.extrude("hub", s3d.polygon(6, hub_d), 15), y=cy, z=-height / 2)
    mount_piece = mounting_web(pitch, web_t, boss, screw, cy)
    pin_frames = s3d.ring(3, pitch, start=90).move(y=cy)
    pins = s3d.at(s3d.cylinder("pin", pin, 8.5), on=pin_frames, z=-height / 2 + base + pin / 2)
    feet = s3d.at(s3d.cylinder("pin foot", pin * 2, pin / 2), on=pin_frames, z=-height / 2 + base)
    s3d.join(lower, upper, post, other, spokes, hub, mount_piece, pins, feet)
    s3d.hole(lower, bore, on=(0, cy))
    rail = front_rail(length=rail_length, r=rail_r, t=2, y=rail_y, z=0.25)
    limit = s3d.extrude("rail limits", s3d.rect(rail_length, depth), height, both=True)
    s3d.intersect(rail, limit)
    tab = s3d.at(s3d.extrude("rail support", s3d.rect(hub_d, wall * 3), 12, both=True), y=inner / 2 - cy, z=0.25)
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
        [s3d.arc(center=(y, z), r=r + t, start=150, end=210), s3d.arc(center=(y, z), r=r, start=210, end=150)]
    )
    return s3d.at(s3d.extrude("rail", profile, length, both=True), rx=90, rz=90)
