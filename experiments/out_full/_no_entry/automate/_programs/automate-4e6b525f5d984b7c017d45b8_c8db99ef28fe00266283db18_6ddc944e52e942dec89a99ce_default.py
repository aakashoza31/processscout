import math
import sand3d as s3d


def clamshell_enclosure():
    cover_carriage = cover_carriage_body()
    housing_base = housing(cover_carriage, "housing_base", x=-65.45, y=-62.21, z=28.57)
    return s3d.assembly(
        "clamshell_enclosure", cover_carriage, housing_base, cover_carriage=cover_carriage, housing_base=housing_base
    )


def housing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    housing_base = s3d.at(housing_base_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", housing_base, frame, kind="prismatic", range=(0, 28.6))
    s3d.joint(f"{name}_spin", housing_base, frame, kind="continuous")
    return housing_base


def cover_carriage_body():
    upper_cover_piece = upper_cover("upper_cover_piece")
    upper_cover_piece = s3d.transform(upper_cover_piece, x=-0.04, y=0.02, z=42.86, rx=180, ry=0, rz=0)
    return s3d.group("cover_carriage", upper_cover_piece)


def housing_base_body(name):
    lower_housing_piece = lower_housing(f"{name}_piece")
    lower_housing_piece = s3d.transform(lower_housing_piece, x=65.41, y=62.23, z=-14.29, rx=0, ry=0, rz=0)
    return s3d.group(name, lower_housing_piece)


def upper_cover(
    name,
    w=146.05,
    d=139.7,
    h=28.58,
    wall=6.35,
    floor=3.18,
    corner=5.08,
    seat_d=31.75,
    bolt_d=7.11,
    counter_d=10.4,
    counter_depth=18,
    vent_d=20.32,
    pilot_d=4.22,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    tray_pocket(body, w, d, h, wall, floor)
    saddle = s3d.at(s3d.extrude("saddle", s3d.rect(2 * wall, 8 * wall), h - floor), z=-h / 2 + floor)
    s3d.join(body, saddle)
    bearing_seat(body, w, h, seat_d)
    mounting_holes(body, w, d, h, bolt_d, counter_d, counter_depth)
    floor_holes(body, wall, h, vent_d, pilot_d)
    return body


def tray_pocket(body, w, d, h, wall, floor):
    s3d.pocket(
        body,
        s3d.rect(w - 2 * wall, d - 2 * wall, r=4 * wall),
        depth=h - floor,
        on=s3d.Frame((0, 0, h / 2)),
    )


def bearing_seat(body, w, h, diameter):
    s3d.hole(body, diameter, on=s3d.Frame((w / 2, 0, h / 2), normal=(1, 0, 0)))


def mounting_holes(body, w, d, h, diameter, counter_d, counter_depth):
    inset = 7.62
    frames = s3d.grid(2, 2, w - 2 * inset, d - 2 * inset)
    s3d.hole(body, diameter, on=frames.move(z=h / 2))
    s3d.hole(
        body,
        counter_d,
        depth=counter_depth,
        on=s3d.grid(2, 2, w - 2 * inset, d - 2 * inset, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1))),
    )


def floor_holes(body, wall, h, vent_d, pilot_d):
    s3d.hole(body, vent_d, on=s3d.grid(4, 2, 5 * wall, 14 * wall).move(z=h / 2))
    s3d.hole(body, pilot_d, on=s3d.grid(2, 1, 40.13).move(z=h / 2))


def lower_housing(
    name,
    w=146.05,
    d=139.7,
    h=28.58,
    wall=6.35,
    floor=3.18,
    bearing_d=31.75,
    port_d=19.05,
    screw_d=7.11,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=port_d - bearing_d / 2 + wall / 2), h, both=True)
    body = hollow(body, w, d, h, wall, floor)
    pedestal = s3d.at(s3d.extrude("bearing pedestal", s3d.rect(2 * wall, 8 * wall), h - floor), z=-h / 2 + floor)
    body = s3d.join(body, pedestal)
    body = bearing_seats(body, w, h, bearing_d)
    body = side_ports(body, w, wall, port_d)
    body = lower_housing_mounting_holes(body, w, d, h, screw_d, wall)
    return body


def hollow(body, w, d, h, wall, floor):
    cavity = s3d.at(
        s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall, r=4 * wall), h - floor),
        z=-h / 2 + floor,
    )
    return s3d.cut(body, cavity)


def bearing_seats(body, w, h, diameter):
    return s3d.hole(body, diameter, on=s3d.Frame((w / 2, 0, h / 2), normal=(1, 0, 0)))


def side_ports(body, w, wall, diameter):
    frames = s3d.grid(2, 1, 8 * wall, on=s3d.Frame((w / 2, 0, 0), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, depth=wall, on=frames)


def lower_housing_mounting_holes(body, w, d, h, diameter, wall):
    frames = s3d.grid(2, 2, w - 2 * (wall + wall / 5), d - 2 * (wall + wall / 5), on=s3d.Frame((0, 0, h / 2)))
    return s3d.hole(body, diameter, on=frames)
