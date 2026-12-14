import math
import sand3d as s3d


def portable_fan():
    fan_housing = fan_housing_body()
    fan_rotor = rotor(fan_housing, "fan_rotor", x=-34.35, y=0.03, z=133.44, ry=-75)
    return s3d.assembly("portable_fan", fan_housing, fan_rotor, fan_housing=fan_housing, fan_rotor=fan_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    fan_rotor = s3d.at(fan_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", fan_rotor, frame, kind="continuous")
    return fan_rotor


def fan_housing_body():
    fan_handle_piece = fan_handle("fan_handle_piece")
    fan_handle_piece = s3d.transform(fan_handle_piece, x=21.5, y=0.03, z=55.01)
    fan_battery_cap_piece = fan_battery_cap("fan_battery_cap_piece")
    fan_battery_cap_piece = s3d.transform(fan_battery_cap_piece, x=19.69, y=0.03, z=1.96)
    fan_motor_cap_piece = fan_motor_cap("fan_motor_cap_piece")
    fan_motor_cap_piece = s3d.transform(fan_motor_cap_piece, x=-17.07, y=0.03, z=128.71)
    fan_head_housing_piece = fan_head_housing("fan_head_housing_piece")
    fan_head_housing_piece = s3d.transform(fan_head_housing_piece, x=17.43, y=0.03, z=119.2)
    return s3d.group(
        "fan_housing", fan_handle_piece, fan_battery_cap_piece, fan_motor_cap_piece, fan_head_housing_piece
    )


def fan_rotor_body(name):
    fan_rotor_piece = fan_blade(f"{name}_piece")
    fan_rotor_piece = s3d.transform(fan_rotor_piece, z=-6.88, rx=180)
    return s3d.group(name, fan_rotor_piece)


def fan_handle(
    name,
    w=49.25,
    d=30,
    h=103,
    core_w=32,
    core_d=10,
    core_x=-1.8,
    bore_d=18,
    pitch=22,
    screw_d=2.5,
    screw_pitch=35.5,
    bottom=0.45,
    top_drop=8.5,
):
    body = s3d.loft(
        name,
        s3d.station(-h / 2 + bottom, w - 5, d - 1, x=core_x),
        s3d.station(0, w - 4, d, x=core_x),
        s3d.station(h / 2, w, d, x=0),
    )
    body = s3d.split(body, s3d.Frame((0, 0, h / 2 - top_drop), normal=(-0.20, 0, -0.98)), keep="above")
    s3d.pocket(body, s3d.rect(core_w, core_d), on=s3d.Frame((core_x, 0, -h / 2), normal=(0, 0, -1)))
    finger_bores(body, w, bore_d, pitch)
    screw_bores(body, h, core_x, screw_d, screw_pitch)
    return body


def finger_bores(body, w, diameter, pitch):
    frame = s3d.Frame((-w / 2 - 4, -20, 5), normal=(0, -1, 0))
    s3d.hole(body, diameter, on=s3d.grid(1, 4, 0, pitch, on=frame))


def screw_bores(body, h, x, diameter, pitch):
    frame = s3d.Frame((x, 0, -h / 2), normal=(0, 0, -1))
    s3d.hole(body, diameter, depth=7, on=s3d.grid(2, 1, pitch, on=frame))


def fan_battery_cap(name, w=45.01, d=30.01, t=4):
    plate = s3d.extrude(name, s3d.ellipse(w, d), t, both=True)
    ends = s3d.grid(2, 1, 35.5)
    s3d.hole(plate, 5.6, depth=3, on=ends)
    s3d.hole(plate, 2.5, depth=1, on=ends.move(z=3))
    s3d.chamfer(plate, 1, edges="bottom")
    return plate


def fan_motor_cap(
    name,
    diameter=45,
    thickness=4,
    bolt_d=2.5,
    counterbore_d=5.6,
    bore_d=6.5,
    bolt_radius=18.5,
    inner_pitch=14,
    bevel=1,
    tilt=105,
):
    cap = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.chamfer(cap, bevel, edges="bottom", angle=45)
    drill_pattern(cap, bolt_d, counterbore_d, thickness - bevel, bolt_radius, inner_pitch)
    s3d.hole(cap, bore_d, on=cap.face("top"))
    shift = bevel * math.sin(math.radians(tilt - 90)) / 2
    return s3d.at(cap, ry=tilt, x=-shift, z=shift)


def drill_pattern(cap, diameter, counterbore_d, depth, radius, pitch):
    rear = cap.face("bottom")
    s3d.hole(cap, diameter, cbore=(counterbore_d, depth), on=s3d.ring(6, radius, start=90, on=rear))
    s3d.hole(cap, diameter, cbore=(counterbore_d, depth), on=s3d.grid(1, 2, 0, pitch, on=rear))


def fan_head_housing(
    name,
    width=77.23,
    depth=45.2,
    height=61.91,
    bore_length=65,
    nose_d=35.66,
    bore_d=30,
    end_t=5,
    tilt=75,
    bolt_d=2.5,
    bolt_circle=37,
    slot_length=32,
    slot_width=10,
    pad_d=30,
    slot_x=2.26,
):
    length = bore_length + end_t
    housing = s3d.cone(name, nose_d, length, d2=depth - 0.2)
    housing = s3d.fillet(housing, end_t, edges="bottom")
    housing = axial_bores(housing, bore_d, bore_length, bolt_d, bolt_circle)
    housing = s3d.at(housing, z=-length / 2)
    housing = s3d.transform(housing, ry=-tilt, x=slot_x / 2)
    housing = mounting_pad(housing, pad_d, end_t, slot_length, slot_width, height, slot_x)
    return housing


def axial_bores(ob, bore_d, bore_length, bolt_d, bolt_circle):
    ob = s3d.hole(ob, bore_d, depth=bore_length, on=ob.face("top"))
    ob = s3d.hole(ob, 6.1, on=ob.face("bottom"))
    ob = s3d.hole(ob, bolt_d, depth=7, on=s3d.ring(6, bolt_circle / 2, on=ob.face("top")))
    return ob


def mounting_pad(ob, pad_d, end_t, slot_length, slot_width, height, slot_x):
    pad_z = -height / 2 + end_t * 2 + end_t / 4
    pad = s3d.at(s3d.extrude("mounting_pad", s3d.ellipse(pad_d + end_t * 2, pad_d), end_t), z=pad_z, x=slot_x)
    ob = s3d.join(ob, pad)
    ob = s3d.pocket(
        ob,
        s3d.rect(slot_length, slot_width),
        depth=height / 2,
        on=s3d.Frame((slot_x, 0, -height / 2), normal=(0, 0, -1)),
    )
    web = slot_width / 10
    slots = s3d.grid(1, 2, 0, (slot_width + web) / 2, on=s3d.Frame((slot_x, 0, height / 2)))
    ob = s3d.pocket(ob, s3d.rect(slot_length, (slot_width - web) / 2), depth=height / 2, on=slots)
    return ob


def fan_blade(name, span=160, width=21.86, thickness=3, hub_d=5, bore_d=2.1, hub_h=10, hub_z=1.88, pitch=40):
    blade = blade_half(name, span / 2, width, thickness, pitch)
    twin = s3d.transform(s3d.copy(blade), rz=180)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_h), z=hub_z - hub_h / 2)
    s3d.join(hub, blade, twin)
    s3d.hole(hub, bore_d)
    return hub


def blade_half(name, length, width, thickness, pitch):
    blade = s3d.loft(
        name,
        s3d.station(0, thickness, width * 0.15),
        s3d.station(length * 0.25, thickness, width * 0.6, x=-thickness / 2, y=-width * 0.12),
        s3d.station(length * 0.5, thickness, width * 0.8, x=-thickness / 2, y=-width * 0.15),
        s3d.station(length * 0.75, thickness, width * 0.65, x=-thickness / 2, y=-width * 0.12),
        s3d.station(length, thickness / 2, width * 0.4, x=-thickness / 2),
    )
    blade = s3d.transform(blade, rz=pitch)
    return s3d.transform(blade, ry=90)
