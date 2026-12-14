import sand3d as s3d
import math


def stepper_motor_drive():
    motor_housing = motor_housing_body()
    pulley_carriage = carriage(motor_housing, "pulley_carriage", x=-0.01, y=0.01, z=60.06)
    return s3d.assembly("stepper_motor_drive", motor_housing, pulley_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pulley_carriage = s3d.at(pulley_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pulley_carriage, frame, kind="prismatic", range=(-43.6, 0))
    return pulley_carriage


def motor_housing_body():
    sleeve_bushing_piece = s3d.transform(sleeve_bushing("sleeve_bushing_piece"), x=-10.91, y=-14.99, z=45.5)
    stepper_motor_piece = s3d.transform(stepper_motor("stepper_motor_piece"), x=-0.01, y=0.01, z=30)
    return s3d.group("motor_housing", sleeve_bushing_piece, stepper_motor_piece)


def pulley_carriage_body(name):
    pulley_carriage_piece = s3d.transform(gt2_pulley(f"{name}_piece"), z=-8.25, rx=180, rz=180)
    return s3d.group(name, pulley_carriage_piece)


def gt2_pulley(
    name, d=16, h=16.5, flange_t=1.5, belt_h=7.5, belt_d=12, bore_d=5, groove_d=1.11, groove_radius=5.81, screw_d=3
):
    bottom = -h / 2
    shoulder = bottom + flange_t + belt_h
    body = s3d.at(s3d.extrude(name, s3d.circle(d), flange_t), z=bottom)
    belt = s3d.at(s3d.extrude("belt", s3d.circle(belt_d), belt_h), z=bottom + flange_t)
    belt = belt_grooves(belt, groove_d, groove_radius, belt_h)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(d), h / 2 - shoulder), z=shoulder)
    body = s3d.join(body, belt, hub)
    body = s3d.hole(body, bore_d)
    return screw_bore(body, screw_d, h / 2 - screw_d)


def belt_grooves(ob, diameter, radius, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(20, radius, on=ob.face("top")))


def screw_bore(ob, diameter, height):
    return s3d.hole(ob, diameter, depth=6, on=s3d.bbox(ob, "-X").move(y=height))


def sleeve_bushing(name):
    ob = s3d.extrude(name, s3d.circle(7.7), 11.0, both=True)
    s3d.hole(ob, 3.7)
    return s3d.at(ob)


def stepper_motor(
    name,
    w=42.3,
    h=60,
    bolt=3.5,
    pitch=31,
    boss_d=22,
    boss_h=2,
    shaft_d=4.5,
    shaft_l=18,
    cap_h=8,
    cap_clip=4,
    body_clip=8,
    bore_depth=4.5,
    rear_bore=8,
    rear_depth=1,
):
    casing_h = h - shaft_l - boss_h
    bottom = -h / 2
    top = bottom + casing_h
    case = s3d.at(s3d.extrude(name, s3d.rect(w, w, chamfer=body_clip), casing_h - 2 * cap_h), z=bottom + cap_h)
    lower = s3d.at(s3d.extrude("lower_cap", s3d.rect(w, w, chamfer=cap_clip), cap_h), z=bottom)
    upper = s3d.at(s3d.extrude("upper_cap", s3d.rect(w, w, chamfer=cap_clip), cap_h), z=top - cap_h)
    case = s3d.join(case, lower, upper)
    case = mounting_bores(case, bolt, pitch, bore_depth, top)
    case = s3d.hole(case, rear_bore, depth=rear_depth, on=s3d.bbox(case, "-Z"))
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=top)
    spindle = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), z=top + boss_h)
    return s3d.join(case, boss, spindle)


def mounting_bores(ob, diameter, pitch, depth, top):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch).move(z=top))
