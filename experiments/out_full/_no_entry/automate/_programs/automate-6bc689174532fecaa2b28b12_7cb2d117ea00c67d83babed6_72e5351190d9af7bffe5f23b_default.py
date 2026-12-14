import math
import sand3d as s3d


def curved_tube_assembly():
    stationary_tube = stationary_tube_body()
    rotating_tubes = tubes(stationary_tube, "rotating_tubes", y=90.77, z=1219.6, rz=10.61)
    return s3d.assembly("curved_tube_assembly", stationary_tube, rotating_tubes)


def tubes(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_tubes = s3d.at(rotating_tubes_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_tubes, frame, kind="continuous")
    return rotating_tubes


def stationary_tube_body():
    curved_tube_3 = s3d.transform(curved_tube("curved_tube_3"), x=17, y=0, z=868.51, rz=10.61)
    return s3d.group("stationary_tube", curved_tube_3)


def rotating_tubes_body(name):
    curved_tube_1 = s3d.transform(curved_tube(f"{name}_curved_tube_1"), z=-960.91, rx=-90, rz=-100.61)
    curved_tube_2 = s3d.transform(curved_tube(f"{name}_curved_tube_2"), z=258.74, rx=90, rz=-100.61)
    return s3d.group(name, curved_tube_1, curved_tube_2)


def curved_tube(name, width=254, depth=517.47, height=702.17, bore=211.84):
    radius = height / 2
    upper = quarter_elbow(name, radius, width, bore)
    upper = s3d.transform(upper, rx=90)
    upper = s3d.transform(upper, rz=90, y=-depth / 2, z=height / 2)
    lower = s3d.transform(s3d.copy(upper), mirror="z")
    return s3d.join(upper, lower)


def quarter_elbow(name, radius, diameter, bore):
    outside = s3d.at(s3d.torus(name, radius * 2, diameter), z=-diameter / 2)
    inside = s3d.at(s3d.torus("inside", radius * 2, bore), z=-bore / 2)
    elbow = s3d.cut(outside, inside)
    extent = radius + diameter / 2
    quadrant = s3d.at(
        s3d.extrude("quadrant", s3d.rect(extent, extent), diameter * 2, both=True),
        x=extent / 2,
        y=-extent / 2,
    )
    return s3d.intersect(elbow, quadrant)
