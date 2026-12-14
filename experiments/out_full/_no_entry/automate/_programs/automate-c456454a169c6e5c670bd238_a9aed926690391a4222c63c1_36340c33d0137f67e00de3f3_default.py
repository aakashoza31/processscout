import math
import sand3d as s3d


def electronics_enclosure():
    enclosure = enclosure_body()
    washer = spinning_washer(enclosure, "washer", x=-20.01, y=64, z=20, rx=90)
    return s3d.assembly("electronics_enclosure", enclosure, washer, washer=washer)


def spinning_washer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    washer = s3d.at(washer_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", washer, frame, kind="continuous")
    return washer


def enclosure_body():
    shell = s3d.transform(enclosure_shell("enclosure_shell"), z=20)
    panel = s3d.transform(inner_panel("inner_panel"), y=0.82, z=1.8)
    cover = s3d.transform(top_cover("top_cover"), y=-0.1, z=38.2)
    carrier = s3d.transform(electronics_carrier("electronics_carrier"), y=-20.6, z=20)
    return s3d.group("enclosure", shell, panel, cover, carrier)


def washer_body(name):
    piece = s3d.transform(port_washer(f"{name}_piece"), z=-0.4)
    return s3d.group(name, piece)


def enclosure_shell(
    name, w=72, length=131.6, h=40, wall=3.6, end_offset=0.8, port_y=43.8, port_d=22, recess_d=29, end_port_d=25
):
    radius = 2 * wall
    outer = s3d.extrude(name, s3d.rect(w, length - 2 * end_offset, r=radius), h, both=True)
    s3d.chamfer(outer, wall / 2, edges="top bottom")
    outer = s3d.at(outer, y=end_offset)
    cavity = s3d.extrude("cavity", s3d.rect(w - 2 * wall, length - 2 * end_offset - 2 * wall, r=wall), h)
    cavity = s3d.at(cavity, y=end_offset, z=-h / 2 + wall)
    opening = s3d.extrude("opening", s3d.rect(w - 4 * wall, length - 2 * end_offset - 4 * wall, r=radius), h, both=True)
    opening = s3d.at(opening, y=end_offset)
    body = s3d.cut(outer, cavity, opening)
    side_port(body, w, wall, port_y, port_d, recess_d)
    s3d.hole(body, end_port_d, depth=wall / 2, on=s3d.Frame((-20.01, length / 2, 0), normal=(0, 1, 0)))
    return body


def side_port(body, w, wall, y, d, recess):
    s3d.hole(body, d, on=s3d.Frame((w / 2, y, 0), normal=(1, 0, 0)), depth=wall * 2)
    s3d.hole(body, recess, on=s3d.Frame((w / 2 - wall, y, 0), normal=(-1, 0, 0)), depth=wall / 2)
    return body


def port_washer(name):
    ob = s3d.extrude(name, s3d.circle(24.0), 0.8, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob)


def inner_panel(name, w=61, h=119, t=3.6, corner=9):
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner), t, both=True)
    recess = s3d.extrude("recess", s3d.rect(w - 8, h - 10, r=5), t / 2)
    recess = s3d.at(recess, z=-t / 2)
    plate = s3d.cut(plate, recess)
    return plate


def top_cover(name, w=64.6, l=128, h=3.6, floor=1.6, radius=12, land=2, tab_w=22):
    end_step = h / 2
    cy = end_step / 2
    length = l - h - end_step
    body = s3d.at(s3d.extrude(name, s3d.rect(w, length, r=h), h, both=True), y=cy)
    tool_x = trough("crosswise", w / 2 - land, h, floor, radius, l)
    tool_y = s3d.at(trough("lengthwise", length / 2 - land, h, floor, radius, w), rz=90, y=cy)
    s3d.cut(body, s3d.intersect(tool_x, tool_y))
    tab = s3d.at(s3d.extrude("lower tab", s3d.rect(tab_w, h), floor), y=-l / 2 + h / 2, z=-h / 2)
    upper = s3d.at(
        s3d.extrude("upper tab", s3d.rect(w - tab_w - land, end_step), floor), y=l / 2 - end_step / 2, z=-h / 2
    )
    return s3d.join(body, tab, upper)


def trough(name, edge, height, floor, radius, length):
    bottom = -height / 2 + floor
    rise = height - floor
    run = math.sqrt(radius * radius - (radius - rise) ** 2)
    flat = edge - run
    angle = math.degrees(math.acos((radius - rise) / radius))
    center_z = bottom + radius
    profile = s3d.poly(
        [
            (-edge, height * 2),
            (-edge, height / 2),
            s3d.arc(center=(-flat, center_z), r=radius, start=270 - angle, end=270),
            (flat, bottom),
            s3d.arc(center=(flat, center_z), r=radius, start=270, end=270 + angle),
            (edge, height * 2),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)


def electronics_carrier(
    name, w=64.2, d=80, h=32.8, floor_t=2, wall=3.18, opening=40, rail_pitch=19.68, latch_w=18.2, latch_r=3, bore_d=2
):
    z0 = -h / 2
    ledge = -0.9
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=3.6), floor_t), z=z0)
    left = carrier_side("left", d, h, wall, opening, z0 + floor_t, -w / 2)
    right = carrier_side("right", d, h, wall, opening, ledge, w / 2 - wall)
    end = s3d.at(s3d.extrude("end", s3d.rect(w, wall), ledge - z0), y=d / 2 - wall / 2, z=z0)
    front = s3d.at(s3d.extrude("front", s3d.rect(w, wall), ledge - z0), y=-d / 2 + wall / 2, z=z0)
    s3d.join(base, left, right, end, front)
    trim = s3d.at(s3d.extrude("tower_trim", s3d.rect(w + 2, 4.15), h), y=-d / 2 + 4.15 / 2, z=ledge)
    s3d.cut(base, trim)
    foot = s3d.extrude("foot", s3d.rect(w - 2 * wall, 2), 2.8)
    feet = s3d.at(foot, on=s3d.grid(1, 2, 0, d - 2 * wall - 2), z=z0 + floor_t)
    s3d.join(base, feet)
    add_latch(base, latch_w, latch_r, wall, d, ledge)
    add_rails(base, rail_pitch, d - 10, floor_t, z0, rise=2.8)
    floor_slots(base, w, d, floor_t, z0)
    s3d.pocket(base, s3d.rect(1.1, 10), depth=floor_t, on=s3d.Frame((-w / 2 + 4, 0, z0 + floor_t)))
    s3d.hole(base, bore_d, on=s3d.Frame((w / 2 - wall / 2, d / 2, 0.3), (0, 1, 0)))
    return base


def carrier_side(name, d, h, t, opening, low, x):
    r = 3
    outline = s3d.poly(
        [
            (-d / 2, -h / 2),
            (d / 2, -h / 2),
            (d / 2, h / 2),
            (opening / 2, h / 2),
            (opening / 2, low + r),
            s3d.tangent_arc((opening / 2 - r, low)),
            (-opening / 2 + r, low),
            s3d.tangent_arc((-opening / 2, low + r)),
            (-opening / 2, h / 2),
            (-d / 2, h / 2),
        ]
    )
    return s3d.extrude(name, outline, t, on=s3d.Frame((x, 0, 0), (1, 0, 0), (0, 0, 1)))


def add_latch(ob, width, r, t, d, z):
    a = width / 2
    outline = s3d.poly(
        [
            (-a - r, z),
            (a + r, z),
            s3d.arc(center=(a + r, z + r), r=r, start=270, end=180),
            (a, z + 4),
            s3d.arc(center=(a - r, z + 4), r=r, start=0, end=90),
            (-a + r, z + 7),
            s3d.arc(center=(-a + r, z + 4), r=r, start=90, end=180),
            (-a, z + r),
            s3d.arc(center=(-a - r, z + r), r=r, start=0, end=-90),
        ]
    )
    latch = s3d.extrude("latch", outline, t, on=s3d.Frame((0, -d / 2 + t, 0), (0, -1, 0), (0, 0, 1)))
    s3d.hole(latch, 2 * r, on=s3d.Frame((0, -d / 2, z + 7), (0, -1, 0)))
    return s3d.join(ob, latch)


def add_rails(ob, pitch, length, t, z, rise):
    profile = s3d.poly([(-t, 0), (t, 0), (t / 2, rise / 2), (t / 2, rise), (-t / 2, rise), (-t / 2, rise / 2)])
    rail = s3d.extrude("rail", profile, length, both=True)
    rail = s3d.at(rail, rx=90, z=z + t, on=s3d.grid(2, 1, pitch))
    return s3d.join(ob, rail)


def floor_slots(ob, w, d, t, z):
    frames = s3d.grid(nx=3, ny=2, px=(w - 25) / 2, py=d - 34, on=s3d.Frame((0, 0, z + t)))
    s3d.pocket(ob, s3d.rect(8, 2.6), depth=t, on=frames)
    cross = s3d.extrude("cross", s3d.rect(2.6, 8), t * 2)
    s3d.cut(ob, s3d.at(cross, on=s3d.grid(2, 1, w - 25), y=-d / 2 + 17, z=z - t / 2))
    s3d.pocket(ob, s3d.rect(2.6, 8), depth=t, on=s3d.Frame((0, d / 2 - 17, z + t)))
    return ob
