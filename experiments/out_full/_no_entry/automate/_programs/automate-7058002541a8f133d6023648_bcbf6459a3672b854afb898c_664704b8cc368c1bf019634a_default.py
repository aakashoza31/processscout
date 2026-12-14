import math
import sand3d as s3d


def pipe_clamp():
    fixed_screw_carrier = fixed_screw_carrier_body()
    band_carriage = carriage(fixed_screw_carrier, "band_carriage", x=0.02, y=30.74, z=112.98)
    wheel_carriage = sliding_spinning_carriage(band_carriage, "wheel_carriage", y=-34, z=-111.94, rx=180)
    return s3d.assembly("pipe_clamp", fixed_screw_carrier, band_carriage, wheel_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    band_carriage = s3d.at(band_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", band_carriage, frame, kind="prismatic", range=(0, 39.6))
    s3d.joint(f"{name}_spin", band_carriage, frame, kind="continuous")
    return band_carriage


def sliding_spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_carriage = s3d.at(wheel_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", wheel_carriage, frame, kind="prismatic", range=(-66.5, 0))
    s3d.joint(f"{name}_spin", wheel_carriage, frame, kind="continuous")
    return wheel_carriage


def fixed_screw_carrier_body():
    thumb_screw_piece = s3d.transform(thumb_screw("thumb_screw_piece"), x=0.02, y=30.74, z=119.48)
    return s3d.group("fixed_screw_carrier", thumb_screw_piece)


def band_carriage_body(name):
    band_carriage_piece = s3d.transform(clamp_band(f"{name}_piece"), y=-35.04, z=-38.58)
    return s3d.group(name, band_carriage_piece)


def wheel_carriage_body(name):
    wheel_carriage_piece = s3d.transform(handwheel(f"{name}_piece"), z=-12.92, ry=-90)
    return s3d.group(name, wheel_carriage_piece)


def thumb_screw(
    name,
    body_d=26,
    height=29,
    shank_d=11.2,
    bore_d=6.2,
    crown_r=30,
    edge_r=2,
    blend_r=0.4,
    chamber_depth=5,
    counterbore_d=8.2,
    counterbore_depth=8,
    seat_d=4.2,
    seat_top=6.3,
    seat_length=0.8,
):
    bottom = -height / 2
    top = height / 2
    low = top + crown_r - 9
    high = bottom
    r = body_d / 2 - edge_r
    dz = math.sqrt((crown_r - edge_r) ** 2 - r * r)
    a = math.degrees(math.atan2(dz, r))
    nr = shank_d / 2 + blend_r
    nz = low - math.sqrt((crown_r + blend_r) ** 2 - nr * nr)
    na = math.degrees(math.atan2(low - nz, nr))
    ca = math.degrees(math.asin((top - high) / crown_r))
    p = s3d.poly(
        [
            (0, bottom),
            (shank_d / 2 - blend_r, bottom),
            s3d.arc(center=(shank_d / 2 - blend_r, bottom + blend_r), r=blend_r, start=-90, end=0),
            (shank_d / 2, nz),
            s3d.arc(center=(nr, nz), r=blend_r, start=180, end=180 - na),
            s3d.arc(center=(0, low), r=crown_r, start=-na, end=-a),
            s3d.arc(center=(r, low - dz), r=edge_r, start=-a, end=0),
            (body_d / 2, high + dz),
            s3d.arc(center=(r, high + dz), r=edge_r, start=0, end=a),
            s3d.arc(center=(0, high), r=crown_r, start=a, end=ca),
            (0, top),
        ]
    )
    part = s3d.revolve(name, p)
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)),
        depth=height - chamber_depth,
        cbore=(counterbore_d, counterbore_depth),
    )
    return annular_seat(part, bore_d, seat_d, shank_d, seat_top, seat_length)


def annular_seat(part, bore_d, seat_d, shank_d, top, length):
    bevel = (bore_d - seat_d) / 2
    base = top - length - bevel
    profile = s3d.poly(
        [(bore_d / 2, base), (seat_d / 2, top - length), (seat_d / 2, top), (shank_d / 2, top), (shank_d / 2, base)]
    )
    lip = s3d.revolve("seat", profile)
    return s3d.join(part, lip)


def clamp_band(
    name,
    outer_d=57,
    bore_d=52,
    band_h=15,
    ear_w=17,
    ear_l=13,
    ear_h=13,
    split=3,
    center_y=1.04,
    ear_end=-40.46,
    boss_y=35.04,
    boss_d=10,
    pin_d=6,
    pin_h=11,
):
    bottom = -20
    top = bottom + band_h
    band = s3d.revolve(
        name,
        [
            (bore_d / 2, bottom),
            (outer_d / 2, bottom),
            (outer_d / 2, top),
            (bore_d / 2 - 2, top),
            (bore_d / 2 - 2, top - 2),
            (bore_d / 2, top - 2),
        ],
    )
    band = s3d.at(band, y=center_y)
    slot = s3d.at(s3d.box("split", split, outer_d / 2, band_h + 2), y=center_y - outer_d / 2, z=bottom - 1)
    band = s3d.cut(band, slot)
    ear = s3d.at(
        s3d.extrude("ear", s3d.rect((ear_w - split) / 2, ear_l, r=1), ear_h),
        x=(ear_w + split) / 4,
        y=ear_end + ear_l / 2,
        z=bottom,
    )
    s3d.join(band, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(boss_d, boss_d), ear_h), y=boss_y - boss_d / 2, z=bottom)
    boss = s3d.at(s3d.cylinder("boss", boss_d, ear_h), y=boss_y, z=bottom)
    collar = s3d.at(s3d.cylinder("collar", boss_d - 2, 12), y=boss_y, z=bottom + ear_h)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_h), y=boss_y, z=5)
    tip = s3d.at(s3d.cylinder("tip", pin_d + 2, 4), y=boss_y, z=16)
    s3d.join(band, bridge, boss, collar, pin, tip)
    drill_ears(band, 4.1, ear_end + 7, bottom + ear_h / 2)
    return band


def drill_ears(ob, d, y, z):
    return s3d.hole(ob, d, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))


def handwheel(
    name,
    thickness=12.28,
    rim_d=51.98,
    hub_d=19.54,
    bore_d=4.2,
    rear=-13.92,
    web_back=-6.62,
    web_front=-3.09,
    hub_end=2.49,
    stem_end=8.99,
    end=14.07,
    recess_d=43.3,
    back_d=40.68,
    stem_d=11.25,
    drive_w=8.3,
    drive_h=7.58,
    scallop_d=26,
    scallop_radius=37.2,
    edge_r=1,
):
    front = rear + thickness + 2 * edge_r
    profile = s3d.poly(
        [
            (0, web_back),
            (back_d / 2, web_back),
            (recess_d / 2, rear),
            (rim_d / 2, rear),
            (rim_d / 2, front),
            (recess_d / 2, front),
            (recess_d / 2, web_front),
            (hub_d / 2, web_front),
            (hub_d / 2, hub_end),
            (stem_d / 2, hub_end),
            (stem_d / 2, stem_end),
            (0, stem_end),
        ]
    )
    wheel = s3d.revolve(name, profile)
    wheel = turned_rounds(wheel, edge_r)
    wheel = scallops(wheel, scallop_d, scallop_radius)
    drive = s3d.at(s3d.extrude("drive", s3d.rect(drive_h, drive_w), end - stem_end), z=stem_end)
    wheel = s3d.join(wheel, drive)
    wheel = axial_bore(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def turned_rounds(wheel, radius):
    return s3d.fillet(wheel, radius)


def scallops(wheel, diameter, radius):
    return s3d.hole(wheel, diameter, on=s3d.ring(8, radius))


def axial_bore(wheel, diameter):
    return s3d.hole(wheel, diameter)
