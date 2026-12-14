import math

import sand3d as s3d


def spotlight_housing_alone():
    b0 = spotlight_housing_body()
    return s3d.assembly("spotlight_housing_alone", b0)


def spotlight_housing_body():
    return s3d.group(
        "spotlight_housing_body",
        s3d.transform(spotlight_housing("spotlight_housing"), x=0, y=0, z=43.62, rx=0, ry=0, rz=0),
    )


def spotlight_housing(
    name,
    w=134.68,
    d=60,
    h=87.25,
    t=3,
    ear_d=20,
    bridge=50,
    rear_gap=17,
    slot_w=15,
    bore_d=46.6,
    counter_d=51,
    counter_depth=2.8,
    bolt_d=6,
    bolt_depth=15,
    bolt_radius=31.82,
    tilt=35,
    base_z=-36.68,
):
    span = w - ear_d
    high = span * math.tan(math.radians(tilt))
    outline = s3d.poly([(-span / 2, base_z), (span / 2, base_z), (-span / 2, base_z + high)])
    ob = s3d.transform(s3d.extrude(name, outline, d, both=True), rx=90)
    back = -span / 2 + t
    bridge_start = back + rear_gap
    bridge_end = bridge_start + bridge
    ob = open_bay(ob, back, bridge_start, d - 2 * t, base_z + t, h * 2)
    ob = open_bay(ob, bridge_end, span / 2, d - 2 * t, base_z + t, h * 2)
    ob = open_bay(ob, bridge_start + bridge / 2, bridge_end, slot_w, base_z + t, h * 2)
    normal = (math.sin(math.radians(tilt)), 0, math.cos(math.radians(tilt)))
    face = s3d.Frame((-11.47, 0, 11.50), normal=normal)
    ob = optical_bore(ob, face, bore_d, counter_d, counter_depth)
    ob = bolt_pattern(ob, face, bolt_d, bolt_depth, bolt_radius)
    floor = s3d.at(s3d.box("floor", span, d, t), z=base_z)
    rear = s3d.at(s3d.box("rear", t, d, high - t), x=-span / 2 + t / 2, z=base_z)
    ob = s3d.join(ob, floor, rear)
    ear = s3d.cylinder("mount", ear_d, t)
    ear = s3d.hole(ear, bolt_d / 2)
    ear = s3d.at(ear, x=span / 2, z=base_z)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(ob, ear, twin)


def open_bay(ob, start, end, width, z, height):
    tool = s3d.at(
        s3d.extrude("bay", s3d.rect(end - start, width), height), x=(start + end) / 2, z=z
    )
    return s3d.cut(ob, tool)


def optical_bore(ob, frame, d, cd, depth):
    return s3d.hole(ob, d, on=frame, cbore=(cd, depth))


def bolt_pattern(ob, frame, d, depth, r):
    return s3d.hole(ob, d, depth=depth, on=s3d.ring(4, r, start=45, on=frame))
