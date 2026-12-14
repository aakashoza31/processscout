import math
import sand3d as s3d


def wheel_support_assembly():
    base = base_body()
    wheel_rotor = rotor(base, "wheel_rotor", x=0.05, y=15.25, z=114.31, rx=-90)
    bearing_carrier = carrier(wheel_rotor, "bearing_carrier", z=-3.33, rx=180)
    return s3d.assembly("wheel_support_assembly", base, wheel_rotor, bearing_carrier)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel = s3d.at(wheel_rotor_body(f"{name}_wheel"), on=frame)
    s3d.joint(f"{name}_spin", wheel, frame, kind="continuous")
    return wheel


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    radial_bearing = s3d.at(bearing_carrier_body(f"{name}_bearing"), on=frame)
    s3d.joint(f"{name}_spin", radial_bearing, frame, kind="continuous")
    return radial_bearing


def base_body():
    support_plate_piece = s3d.transform(support_plate("base_body_piece"), x=0.05, y=0.05, z=76.21, rx=90, ry=0, rz=0)
    return s3d.group("base_body", support_plate_piece)


def wheel_rotor_body(name):
    wheel_piece = s3d.transform(wheel(f"{name}_piece"), x=0, y=0, z=-12, rx=90, ry=0, rz=-5.4)
    return s3d.group(name, wheel_piece)


def bearing_carrier_body(name):
    radial_bearing_piece = s3d.transform(radial_bearing(f"{name}_piece"), x=0, y=0, z=3.71, rx=90, ry=0, rz=0)
    return s3d.group(name, radial_bearing_piece)


def wheel(
    name,
    d=127,
    thickness=14,
    pin_d=5,
    pin_length=10,
    bore_d=28.88,
    inner_d=18.88,
    hub_d=32.88,
    flange_t=4,
    relief_depth=1,
    rim_width=6,
    spoke_angle=1,
    count=10,
):
    front = thickness / 2
    rear = front - flange_t
    hub_length = pin_d
    hub_rear = -relief_depth
    plate = s3d.at(s3d.extrude(name, s3d.circle(d), flange_t), rx=90, y=front)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), hub_length), rx=90, y=hub_rear + hub_length)
    plate = s3d.join(plate, hub)
    plate = centre_bores(plate, inner_d, bore_d, front, thickness, pin_d)
    plate = rear_reliefs(plate, hub_d / 2, d / 2 - rim_width, rear, relief_depth, count, spoke_angle)
    pins = s3d.at(
        s3d.extrude("pin", s3d.circle(pin_d), pin_length, both=True),
        on=s3d.ring(
            count,
            d / 2 - (thickness - pin_length) + relief_depth,
            start=90,
            on=s3d.Frame((0, rear - pin_length / 2, 0), normal=(0, 1, 0)),
        ),
    )
    return s3d.join(plate, pins)


def centre_bores(ob, inner_d, bore_d, front, length, counter_depth):
    face = s3d.Frame((0, front, 0), normal=(0, 1, 0))
    return s3d.hole(ob, inner_d, on=face, depth=length, cbore=(bore_d, counter_depth))


def rear_reliefs(ob, inner_r, outer_r, rear, depth, count, spoke_angle):
    half_gap = spoke_angle / 2
    sector = 360 / count
    profile = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=outer_r, start=half_gap, end=sector - half_gap),
            s3d.arc(center=(0, 0), r=inner_r, start=sector - half_gap, end=half_gap),
        ]
    )
    return s3d.pocket(
        ob,
        profile,
        depth=depth,
        on=s3d.ring(count, 0, start=90, on=s3d.Frame((0, rear, 0), normal=(0, -1, 0))),
    )


def radial_bearing(name, diameter=25.4, length=7.92, bore_d=9.53):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 0.25, edges="top bottom")
    return s3d.at(body, rx=90)


def support_plate(name, w=76.2, length=152.4, height=30.4):
    t = 2
    radius = w / 2
    straight = length - radius
    plate = s3d.extrude("plate", s3d.rect(w, straight), t, both=True)
    plate = s3d.at(plate, y=-radius / 2, z=-14.2)
    nose = s3d.at(s3d.cylinder("rounded_end", w, t), y=straight / 2 - radius / 2, z=-14.2)
    s3d.join(plate, nose)
    lug = s3d.extrude("lug", s3d.rect(9.5, 10), 19.05, both=True)
    lug = s3d.at(lug, y=-30.7, z=-3.675)
    boss = s3d.at(s3d.cylinder("boss", 14, 3), y=38.1, z=-11.7)
    pin = s3d.at(s3d.cylinder("pin", 9.23, 25.4), y=38.1, z=-10.2)
    s3d.join(plate, lug, boss, pin)
    return plate
