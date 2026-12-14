import math
import sand3d as s3d


def ball_launcher():
    plunger_carriage = plunger_carriage_body()
    barrel_carriage = carriage(plunger_carriage, "barrel_carriage", x=-0.01, z=309.96, rx=180)
    projectile_carriage = projectile(barrel_carriage, "projectile_carriage", z=294.93)
    return s3d.assembly("ball_launcher", plunger_carriage, barrel_carriage, projectile_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    barrel_carriage = s3d.at(barrel_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", barrel_carriage, frame, kind="prismatic", range=(-184.5, 0))
    s3d.joint(f"{name}_spin", barrel_carriage, frame, kind="continuous")
    return barrel_carriage


def projectile(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    projectile_carriage = s3d.at(projectile_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", projectile_carriage, frame, kind="prismatic", range=(-174.7, 0))
    return projectile_carriage


def plunger_carriage_body():
    plunger_tube_piece = s3d.transform(tube("plunger_tube_piece", d=30, bore=25, length=150), x=-0.01, z=309.96)
    plunger_cap_piece = s3d.transform(plunger_cap("plunger_cap_piece"), x=-0.01, z=384.96)
    baffle_piece = s3d.transform(baffle("baffle_piece"), x=-0.01, z=233.71)
    return s3d.group("plunger_carriage", plunger_tube_piece, plunger_cap_piece, baffle_piece)


def barrel_carriage_body(name):
    barrel_carriage_piece = s3d.transform(tube(f"{name}_piece", d=36.5, bore=30, length=135), z=172.71)
    return s3d.group(name, barrel_carriage_piece)


def projectile_carriage_body(name):
    projectile_carriage_piece = projectile_ball(f"{name}_piece")
    return s3d.group(name, projectile_carriage_piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def projectile_ball(name, diameter=30):
    return s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)


def plunger_cap(name, diameter=32.5, height=8.5, bore_diameter=30, bore_depth=7.5):
    cap = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(cap, bore_diameter, depth=bore_depth, on=s3d.local(cap, z=-height / 2, rx=180))
    return cap


def baffle(name, d=30, bore_d=21.5, t=2.5, slot_width=2.14):
    ring = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(ring, bore_d)
    tool = s3d.extrude("opening", s3d.rect(4, slot_width), t + 2, both=True)
    tools = s3d.at(tool, on=s3d.ring(6, bore_d / 2 + 0.8))
    s3d.cut(ring, tools)
    return ring
