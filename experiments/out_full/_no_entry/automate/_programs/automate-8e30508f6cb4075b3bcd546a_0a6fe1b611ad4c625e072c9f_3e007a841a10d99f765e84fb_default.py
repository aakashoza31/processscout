import math
import sand3d as s3d


def sliding_shaft_mount():
    shaft_support = shaft_support_body()
    sliding_shaft = shaft_slider(shaft_support, "sliding_shaft", x=0.02, y=-0.01, z=12.74, rx=180)
    return s3d.assembly("sliding_shaft_mount", shaft_support, sliding_shaft)


def shaft_slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shaft = s3d.at(sliding_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_shaft, frame, kind="prismatic", range=(0, 6.9))
    s3d.joint(f"{name}_spin", sliding_shaft, frame, kind="continuous")
    return sliding_shaft


def shaft_support_body():
    hex_spacer_piece = s3d.transform(hex_spacer("shaft_support_hex_spacer"), x=0.02, y=-0.01, z=0.84, rx=0, ry=0, rz=0)
    bearing_plate_piece = s3d.transform(
        bearing_plate("shaft_support_bearing_plate"), x=0.02, y=-0.01, z=6.39, rx=0, ry=0, rz=0
    )
    lock_nut_piece = s3d.transform(lock_nut("shaft_support_lock_nut"), x=0.02, y=-0.01, z=7.26, rx=0, ry=0, rz=0)
    return s3d.group("shaft_support", hex_spacer_piece, bearing_plate_piece, lock_nut_piece)


def sliding_shaft_body(name):
    piece = s3d.transform(shaft(f"{name}_piece"), x=0, y=0, z=-6.93, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(9.53), 25.4, both=True))


def hex_spacer(name, across_corners=16.5, thickness=1.587):
    body = s3d.extrude(name, s3d.polygon(6, across_corners), thickness)
    return s3d.at(body, z=-thickness / 2)


def bearing_plate(
    name,
    length=76.2,
    width=25.4,
    plate_t=6.35,
    boss_d=22.23,
    boss_h=6.35,
    hole_d=6.35,
    hole_pitch=55.58,
    center_d=9.53,
    socket_flat=14.66,
    roof=3.18,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(length, width), plate_t), z=-plate_t)
    boss = s3d.cylinder("boss", boss_d, boss_h)
    plate = s3d.join(plate, boss)
    plate = mounting_holes(plate, hole_d, hole_pitch)
    plate = s3d.hole(plate, center_d)
    plate = underside_socket(plate, socket_flat, plate_t + roof)
    return plate


def mounting_holes(plate, diameter, pitch):
    return s3d.hole(plate, diameter, on=s3d.grid(2, 1, pitch))


def underside_socket(plate, across_flats, depth):
    return s3d.pocket(
        plate, s3d.polygon(6, across_flats / math.cos(math.radians(30))), depth=depth, on=s3d.bbox(plate, "-Z")
    )


def lock_nut(
    name, across_corners=16.5, body_h=6.35, bore_d=9.53, collar_d=13.06, collar_h=1.47, rim_radius=1.78, total_h=8.09
):
    bottom = -total_h / 2
    shoulder = bottom + body_h
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, across_corners), body_h), z=bottom)
    collar = make_collar(collar_d, bore_d, collar_h, rim_radius)
    return s3d.join(body, s3d.at(collar, z=shoulder))


def make_collar(d, bore_d, h, r):
    outer = d / 2
    inner = bore_d / 2
    end_angle = 180 + math.degrees(math.asin((r - h) / r))
    end_r = outer - math.sqrt(r * r - (r - h) ** 2)
    profile = s3d.poly([(inner, 0), (outer, 0), s3d.arc(center=(outer, r), r=r, start=270, end=end_angle), (inner, h)])
    return s3d.revolve("collar", profile)
