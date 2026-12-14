import math
import sand3d as s3d


def nested_bushing_assembly():
    outer_housing = outer_housing_body()
    inner_carrier = inner_bushing_mount(outer_housing, "inner_carrier", x=6.99, z=25.48, ry=90)
    middle_carrier = middle_bushing_mount(inner_carrier, "middle_carrier")
    return s3d.assembly("nested_bushing_assembly", outer_housing, inner_carrier, middle_carrier)


def inner_bushing_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_carrier = s3d.at(inner_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", inner_carrier, frame, kind="continuous")
    return inner_carrier


def middle_bushing_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    middle_carrier = s3d.at(middle_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", middle_carrier, frame, kind="continuous")
    return middle_carrier


def outer_housing_body():
    outer_housing_piece = s3d.transform(outer_bushing("outer_housing_piece"), x=-0.01, z=25.48)
    return s3d.group("outer_housing", outer_housing_piece)


def inner_carrier_body(name):
    inner_carrier_piece = s3d.transform(inner_bushing(f"{name}_piece"), z=-7, ry=90)
    return s3d.group(name, inner_carrier_piece)


def middle_carrier_body(name):
    middle_carrier_piece = s3d.transform(middle_bushing(f"{name}_piece"), z=-6.9, ry=90)
    return s3d.group(name, middle_carrier_piece)


def outer_bushing(name, length=14, outer_d=47, bore_d=41):
    sleeve = s3d.at(s3d.tube(name, outer_d, bore_d, length), x=-length / 2, ry=90)
    s3d.fillet(sleeve, 1, edges="top bottom")
    return sleeve


def middle_bushing(name):
    ob = s3d.extrude(name, s3d.circle(40.8), 13.8, both=True)
    s3d.hole(ob, 26.2)
    return s3d.at(ob, ry=90)


def inner_bushing(name, length=14, outer_d=26, bore_d=20):
    body = s3d.tube(name, outer_d, bore_d, length)
    body = s3d.at(body, z=-length / 2)
    return s3d.transform(body, ry=90)
