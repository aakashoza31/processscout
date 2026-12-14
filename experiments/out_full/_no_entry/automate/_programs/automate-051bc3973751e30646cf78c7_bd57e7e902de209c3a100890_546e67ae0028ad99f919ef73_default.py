import sand3d as s3d
import math


def six_spoke_rotor():
    rotor_core = rotor_core_body()
    east_roller = roller(rotor_core, "east_roller", x=71.01, y=26.62, z=96.32, rx=-90, ry=-0.1)
    northwest_roller = roller(rotor_core, "northwest_roller", x=-35.61, y=26.62, z=157.64, rx=-90, ry=-30.1)
    northeast_roller = roller(rotor_core, "northeast_roller", x=35.4, y=26.62, z=157.76, rx=-90, ry=29.9)
    southwest_roller = roller(rotor_core, "southwest_roller", x=-35.4, y=26.62, z=34.64, rx=-90, ry=29.9)
    west_roller = roller(rotor_core, "west_roller", x=-71.01, y=26.62, z=96.08, rx=-90, ry=-0.1)
    southeast_roller = roller(rotor_core, "southeast_roller", x=35.61, y=26.62, z=34.76, rx=-90, ry=-30.1)
    return s3d.assembly(
        "six_spoke_rotor",
        rotor_core,
        east_roller,
        northwest_roller,
        northeast_roller,
        southwest_roller,
        west_roller,
        southeast_roller,
    )


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(roller_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def rotor_core_body():
    roller_shaft_1 = s3d.transform(roller_shaft("roller_shaft_1"), x=0, y=-25.45, z=96.2, rx=0, ry=0, rz=0)
    rotor_spoke_1 = s3d.transform(rotor_spoke("rotor_spoke_1"), x=-35.61, y=45.8, z=157.64, rx=0, ry=-30.1, rz=0)
    rotor_spoke_2 = s3d.transform(rotor_spoke("rotor_spoke_2"), x=71.01, y=45.8, z=96.32, rx=0, ry=-0.1, rz=0)
    rotor_spoke_3 = s3d.transform(rotor_spoke("rotor_spoke_3"), x=35.61, y=45.8, z=34.76, rx=0, ry=-30.1, rz=0)
    rotor_spoke_4 = s3d.transform(rotor_spoke("rotor_spoke_4"), x=-71.01, y=45.8, z=96.08, rx=0, ry=-0.1, rz=0)
    central_hub_piece = s3d.transform(central_hub("central_hub_piece"), x=0, y=45.8, z=96.2, rx=0, ry=0, rz=0)
    rotor_spoke_5 = s3d.transform(rotor_spoke("rotor_spoke_5"), x=35.4, y=45.8, z=157.76, rx=0, ry=29.9, rz=0)
    rotor_spoke_6 = s3d.transform(rotor_spoke("rotor_spoke_6"), x=-35.4, y=45.8, z=34.64, rx=0, ry=29.9, rz=0)
    return s3d.group(
        "rotor_core",
        roller_shaft_1,
        rotor_spoke_1,
        rotor_spoke_2,
        rotor_spoke_3,
        rotor_spoke_4,
        central_hub_piece,
        rotor_spoke_5,
        rotor_spoke_6,
    )


def roller_body(name):
    piece = s3d.transform(roller_shaft(f"{name}_piece"), x=0, y=0, z=-45.85, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def roller_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(39.67), 91.69, both=True), rx=90)


def rotor_spoke(name):
    return s3d.extrude(name, s3d.rect(50.8, 38.35), 50.8, both=True)


def central_hub(name, width=91.31, depth=50.8, height=105.33, bore_d=25.4):
    half_width = width / 2
    half_height = height / 2
    profile = s3d.poly(
        [
            (0, half_height),
            (half_width, half_height / 2),
            (half_width, -half_height / 2),
            (0, -half_height),
            (-half_width, -half_height / 2),
            (-half_width, half_height / 2),
        ]
    )
    hub = s3d.extrude(name, profile, depth, both=True)
    hub = s3d.at(hub, rx=90)
    s3d.hole(hub, bore_d, on=s3d.Frame(normal=(0, 1, 0)))
    return hub
