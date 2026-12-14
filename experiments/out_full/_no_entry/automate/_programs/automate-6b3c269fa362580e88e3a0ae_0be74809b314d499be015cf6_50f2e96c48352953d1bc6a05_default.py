import math
import sand3d as s3d


def motorized_vent_register():
    vent_housing = vent_housing_body()
    driven_louver = louver(vent_housing, "driven_louver", side=-1)
    paired_louver = louver(vent_housing, "paired_louver")
    worm_wheel_carrier = worm_wheel_axle(driven_louver, "worm_wheel_carrier", z=213.36, rx=-180, rz=19.03)
    louver_gear_carrier = louver_gear_axle(paired_louver, "louver_gear_carrier", z=213.36)
    return s3d.assembly(
        "motorized_vent_register", vent_housing, driven_louver, paired_louver, worm_wheel_carrier, louver_gear_carrier
    )


def vent_housing_body():
    grille = s3d.transform(vent_grille("vent_housing_vent_grille"), z=47.26)
    board = s3d.transform(rpi0w("vent_housing_rpi0w"), x=109.94, y=-6.35, z=64.05)
    motor = s3d.transform(vent_motor("vent_housing_vent_motor"), x=127.57, y=-3.13, z=46.27)
    worm = s3d.transform(drive_worm("vent_housing_drive_worm"), x=127.57, y=-16.49, z=46.27)
    return s3d.group("vent_housing_body", grille, board, motor, worm)


def louver(parent, name, side=1):
    frame = s3d.local(parent, -122.24, 22.05 * side, 28.21, 0, 90, 0)
    blade = s3d.at(louver_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", blade, frame, kind="continuous")
    return blade


def worm_wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carrier = s3d.at(worm_wheel_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", carrier, frame, kind="continuous")
    return carrier


def louver_gear_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carrier = s3d.at(louver_gear_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", carrier, frame, kind="continuous")
    return carrier


def louver_body(name):
    piece = s3d.transform(vent_louver(f"{name}_piece"), z=107.95, ry=90)
    return s3d.group(name, piece)


def worm_wheel_carrier_body(name):
    gear = s3d.transform(spur_gear(f"{name}_spur_gear"), z=-1.59, rx=90)
    wheel = s3d.transform(worm_wheel(f"{name}_worm_wheel"), z=-8.74, ry=90)
    return s3d.group(name, gear, wheel)


def louver_gear_carrier_body(name):
    piece = s3d.transform(spur_gear(f"{name}_piece"), z=1.59, rx=90)
    return s3d.group(name, piece)


def vent_louver(name, length=215.9, width=43.66, thickness=3.96):
    blade = s3d.extrude(name, s3d.rect(length, width), thickness)
    shaft = s3d.at(s3d.extrude(name + "_shaft", s3d.circle(thickness), length, both=True), ry=90, z=thickness / 2)
    s3d.join(blade, shaft)
    return s3d.at(blade, z=-thickness / 2)


def spur_gear(name):
    ob = s3d.extrude(name, s3d.circle(44.45), 3.18, both=True)
    s3d.hole(ob, 3.99)
    return s3d.at(ob, rx=90)


def vent_grille(name, w=292.1, d=139.7, h=47.63, t=3.175, flange=23.81, pitch=12.7, slat_t=2.61):
    ow = w - 2 * flange
    od = d - 2 * (flange - t)
    iw = ow - 2 * t
    id = od - 2 * t
    top = h / 2
    rim = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=t * 2), t), z=top - t)
    s3d.pocket(rim, s3d.rect(iw, id), on=rim.face("top"))
    sleeve = s3d.at(s3d.extrude("sleeve", s3d.rect(ow, od, r=t * 2), h - t), z=-top)
    s3d.pocket(sleeve, s3d.rect(iw, id, r=t), on=sleeve.face("top"))
    s3d.join(rim, sleeve)
    add_louvers(rim, id, top, t, pitch, slat_t)
    divider = s3d.at(s3d.extrude("divider", s3d.rect(slat_t, id), h / 2 + t / 2), x=iw / 2 - pitch - slat_t * 2, z=-top)
    s3d.join(rim, divider)
    return rim


def add_louvers(ob, span, top, t, pitch, thickness):
    drop = t * 3
    shift = drop / 2
    profile = s3d.poly([(0, top - drop), (thickness, top - drop), (thickness + shift, top), (shift, top)])
    blade = s3d.extrude("louver", profile, span, both=True)
    blade = s3d.at(blade, rx=90)
    half = s3d.at(blade, on=s3d.grid(9, 1, pitch, on=s3d.Frame((pitch * 5, 0, 0))))
    s3d.join(ob, half)
    opposite = s3d.transform(s3d.copy(ob), mirror="x")
    s3d.join(ob, opposite)
    center_profile = s3d.poly(
        [
            (-shift - thickness, top),
            (-thickness / 2, top - drop),
            (thickness / 2, top - drop),
            (shift + thickness, top),
            (shift, top),
            (0, top - drop + thickness),
            (-shift, top),
        ]
    )
    center = s3d.at(s3d.extrude("center_louver", center_profile, span, both=True), rx=90)
    s3d.join(ob, center)


def rpi0w(name, w=30, length=65, thickness=5, hole_d=2.5):
    plate = s3d.extrude(name, s3d.rect(w, length, r=3), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 7, length - 7))
    return plate


def worm_wheel(
    name,
    width=11.13,
    diameter=25.4,
    bore_d=3.96,
    recess_d=20.62,
    hub_d=8.74,
    hub_length=8.74,
    ring_d=28.55,
    outer_r=3.17,
    inner_r=5.56,
):
    half = width / 2
    radius = diameter / 2
    ring_radius = ring_d / 2
    back = hub_length - half
    outer_angle = math.degrees(math.acos((radius - ring_radius) / outer_r))
    inner_angle = math.degrees(math.acos((recess_d / 2 - ring_radius) / inner_r))
    back_angle = 180 - math.degrees(math.asin(back / inner_r))
    inner_back = ring_radius - math.sqrt(inner_r**2 - back**2)
    outer_end = math.sqrt(outer_r**2 - (radius - ring_radius) ** 2)
    profile = s3d.poly(
        [
            (0, -half),
            (hub_d / 2, -half),
            (hub_d / 2, back),
            (inner_back, back),
            s3d.arc(center=(ring_radius, 0), r=inner_r, start=back_angle, end=360 - inner_angle),
            (recess_d / 2, -half),
            (radius, -half),
            (radius, -outer_end),
            s3d.arc(center=(ring_radius, 0), r=outer_r, start=360 - outer_angle, end=outer_angle),
            (radius, half),
            (0, half),
        ]
    )
    wheel = s3d.revolve(name, profile)
    axial_bore(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def axial_bore(wheel, diameter):
    return s3d.hole(wheel, diameter)


def vent_motor(name, width=10, length=35.6, height=12):
    housing_length = 9
    housing = s3d.at(s3d.extrude("housing", s3d.rect(width, housing_length), height, both=True), y=-3.3)
    round_body = s3d.at(s3d.extrude("round_body", s3d.circle(height), 15.1, both=True), y=8.75, rx=90)
    limit = s3d.at(s3d.extrude("limit", s3d.rect(width, 15.1), height, both=True), y=8.75)
    motor = s3d.intersect(round_body, limit)
    rear_shaft = s3d.at(s3d.extrude("rear_shaft", s3d.circle(3), 10, both=True), y=-12.8, rx=90)
    front_shaft = s3d.at(s3d.extrude("front_shaft", s3d.circle(5), 1.5, both=True), y=17.05, rx=90)
    s3d.join(housing, motor, rear_shaft, front_shaft)
    return housing


def drive_worm(name, shaft_d=6.35, length=11.13, bore_d=3.02, flat_z=1.01):
    body = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), rx=90)
    d_bore(body, bore_d, flat_z, length)
    return body


def d_bore(body, diameter, flat_height, length):
    angle = math.degrees(math.asin(flat_height / (diameter / 2)))
    profile = s3d.poly([s3d.arc(center=(0, 0), r=diameter / 2, start=180 - angle, end=360 + angle)])
    s3d.pocket(body, profile, depth=length, on=s3d.bbox(body, "+Y"))
