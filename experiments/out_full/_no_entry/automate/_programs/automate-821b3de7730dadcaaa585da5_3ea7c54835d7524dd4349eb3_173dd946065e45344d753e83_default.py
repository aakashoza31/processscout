import sand3d as s3d
import math


def shaft_hub_coupling():
    shaft_rotor = shaft_rotor_body()
    hub_rotor = hub(shaft_rotor, "hub_rotor", x=0.01, y=-0.02, z=0.04)
    return s3d.assembly("shaft_hub_coupling", shaft_rotor, hub_rotor)


def hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hub_rotor = s3d.at(hub_rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", hub_rotor, frame, kind="continuous")
    return hub_rotor


def shaft_rotor_body():
    drive_shaft_piece = drive_shaft("shaft_rotor_piece")
    drive_shaft_piece = s3d.transform(drive_shaft_piece, x=0.01, y=-0.02, z=50.04)
    return s3d.group("shaft_rotor", drive_shaft_piece)


def hub_rotor_body(name):
    bolt_circle_hub_piece = bolt_circle_hub(f"{name}_piece")
    bolt_circle_hub_piece = s3d.transform(bolt_circle_hub_piece, x=0, y=0, z=50, rz=-9.96)
    return s3d.group(name, bolt_circle_hub_piece)


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(60.0), 100.0, both=True))


def bolt_circle_hub(name, diameter=120, height=100, bore_d=60, bolt_d=8, bolt_radius=45):
    hub = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(hub, bore_d)
    drill_bolt_circle(hub, bolt_d, bolt_radius)
    return hub


def drill_bolt_circle(hub, bolt_d, bolt_radius):
    s3d.hole(hub, bolt_d, on=s3d.ring(6, bolt_radius, start=-7.5))
