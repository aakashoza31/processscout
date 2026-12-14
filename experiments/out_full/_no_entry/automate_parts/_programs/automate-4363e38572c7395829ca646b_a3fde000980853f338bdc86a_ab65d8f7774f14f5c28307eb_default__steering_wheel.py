import math

import sand3d as s3d


def steering_wheel_alone():
    b0 = steering_wheel_body()
    return s3d.assembly("steering_wheel_alone", b0)


def steering_wheel_body():
    return s3d.group(
        "steering_wheel_body",
        s3d.transform(steering_wheel("steering_wheel"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def steering_wheel(
    name, diameter=100, thickness=30, rim_bore=60, hub_d=26.1, bore=16.1, web_thickness=10, spokes=5
):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(wheel, bore)
    s3d.hole(wheel, rim_bore, on=wheel.face("top"), depth=thickness - web_thickness)
    sector_openings(wheel, rim_bore / 2, hub_d / 2, thickness, spokes)
    return s3d.at(wheel, rx=90)


def sector_openings(wheel, outer_r, inner_r, depth, count):
    angle = 180 / count
    a = math.radians(angle)
    profile = s3d.poly(
        [
            (inner_r, 0),
            (outer_r, 0),
            s3d.arc(center=(0, 0), r=outer_r, start=0, end=angle),
            (inner_r * math.cos(a), inner_r * math.sin(a)),
            s3d.arc(center=(0, 0), r=inner_r, start=angle, end=0),
        ]
    )
    tool = s3d.extrude("opening", profile, depth, both=True)
    tools = s3d.at(tool, on=s3d.ring(count, 0, start=angle / 2))
    s3d.cut(wheel, tools)
