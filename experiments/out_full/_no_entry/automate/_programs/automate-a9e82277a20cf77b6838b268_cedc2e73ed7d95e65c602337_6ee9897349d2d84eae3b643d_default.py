import sand3d as s3d
import math


def sink_drain_assembly():
    drain_outlet = drain_outlet_body()
    telescoping_extension = extension(drain_outlet, "telescoping_extension", z=127)
    return s3d.assembly("sink_drain_assembly", drain_outlet, telescoping_extension)


def extension(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    telescoping_extension = s3d.at(telescoping_extension_body(name), on=frame)
    s3d.joint(f"{name}_spin", telescoping_extension, frame, kind="continuous")
    return telescoping_extension


def drain_outlet_body():
    drain_outlet_piece = s3d.transform(flanged_drain_tube("drain_outlet_piece"), z=203.83)
    return s3d.group("drain_outlet", drain_outlet_piece)


def telescoping_extension_body(name):
    telescoping_extension_piece = s3d.transform(drain_extension_tube(f"{name}_piece"), z=-38.1)
    return s3d.group(name, telescoping_extension_piece)


def drain_extension_tube(name):
    ob = s3d.extrude(name, s3d.circle(38.35), 177.8, both=True)
    s3d.hole(ob, 37.46)
    return s3d.at(ob)


def flanged_drain_tube(
    name, body_d=31.75, body_l=91.88, mid_d=33.6, mid_l=37.17, upper_d=34.16, upper_l=21.31, flange_d=52.58
):
    body = s3d.at(s3d.extrude("barrel", s3d.circle(body_d), body_l + 1, both=True), z=-30.89)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(mid_d), mid_l + 1, both=True), z=34.12)
    upper = s3d.at(s3d.extrude("upper", s3d.circle(upper_d), upper_l + 1, both=True), z=63.64)
    lip = s3d.at(s3d.cone("lip", flange_d, 0.81, d2=upper_d), z=75.78)
    part = s3d.join(body, middle, upper, lip)
    s3d.hole(part, 30.86)
    return part
