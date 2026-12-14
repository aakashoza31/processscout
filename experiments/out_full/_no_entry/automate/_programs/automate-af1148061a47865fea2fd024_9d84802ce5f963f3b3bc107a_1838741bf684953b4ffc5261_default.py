import math
import sand3d as s3d


def handwheel():
    wheel_carrier = wheel_carrier_body()
    handle_carrier = handle(wheel_carrier, "handle_carrier", x=0.03, y=0.03, z=154.49, ry=-90)
    return s3d.assembly(
        "handwheel", wheel_carrier, handle_carrier, wheel_carrier=wheel_carrier, handle_carrier=handle_carrier
    )


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_carrier = s3d.at(handle_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", handle_carrier, frame, kind="prismatic", range=(-21, 21))
    s3d.joint(f"{name}_spin", handle_carrier, frame, kind="continuous")
    return handle_carrier


def wheel_carrier_body():
    hub_flange_piece = hub_flange("wheel_carrier_hub_flange")
    hub_flange_piece = s3d.transform(hub_flange_piece, x=-76.84, y=0.03, z=154.49)
    handwheel_disc_piece = handwheel_disc("wheel_carrier_handwheel_disc")
    handwheel_disc_piece = s3d.transform(handwheel_disc_piece, x=-65.56, y=0.03, z=154.49, rz=180)
    return s3d.group("wheel_carrier", hub_flange_piece, handwheel_disc_piece)


def handle_carrier_body(name):
    handle_carrier_piece = handle_rod(f"{name}_piece")
    handle_carrier_piece = s3d.transform(handle_carrier_piece, rx=90)
    return s3d.group(name, handle_carrier_piece)


def hub_flange(name, length=25, flange_d=50, bore_d=16, bolt_d=6, hub_d=25):
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), 5, both=True), ry=90, x=10)
    hub = s3d.at(s3d.extrude(name + "_hub", s3d.circle(hub_d), length - 5, both=True), ry=90, x=-2.5)
    s3d.join(flange, hub)
    s3d.hole(flange, bore_d, depth=length, on=s3d.local(flange, rx=0))
    s3d.hole(flange, bolt_d, depth=5, on=s3d.ring(4, 20).move(x=10).turn(ry=90))
    return flange


def handle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(16.0), 210.0, both=True), rx=90)


def handwheel_disc(name, thickness=7.55, diameter=308.93, bore_d=50):
    r = diameter / 2
    half = thickness / 2
    inner = bore_d / 2
    profile = [(inner, -half), (r, -half), (r, half), (120, half), (30, 1.66), (25, -2.5), (inner, -half)]
    disc = s3d.revolve(name, profile)
    disc = s3d.at(disc, ry=90)
    return disc
