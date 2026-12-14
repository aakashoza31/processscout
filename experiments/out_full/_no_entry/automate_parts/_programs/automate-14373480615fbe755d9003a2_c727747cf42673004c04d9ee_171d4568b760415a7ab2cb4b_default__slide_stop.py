import math

import sand3d as s3d


def slide_stop_alone():
    b0 = slide_stop_body()
    return s3d.assembly("slide_stop_alone", b0)


def slide_stop_body():
    return s3d.group(
        "slide_stop_body",
        s3d.transform(slide_stop("slide_stop"), x=0, y=0, z=1.91, rx=0, ry=0, rz=0),
    )


def slide_stop(
    name, length=2.54, width=3.003, height=3.81, nose_width=1.78, nose_length=0.254, roof_angle=10
):
    radius = height / 2
    tangent_y = -radius * math.sin(math.radians(roof_angle))
    tangent_z = radius * math.cos(math.radians(roof_angle))
    edge_z = tangent_z + (-width / 2 - tangent_y) * math.tan(math.radians(roof_angle))
    roof = s3d.poly(
        [
            (-width / 2, -radius),
            (radius, -radius),
            (radius, 0),
            s3d.arc(center=(0, 0), r=radius, start=0, end=90 + roof_angle),
            (-width / 2, edge_z),
        ]
    )
    part = s3d.at(s3d.extrude(name, roof, length, both=True), rx=90, rz=90)
    plan = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2 - nose_length, -nose_width / 2),
            (length / 2, -nose_width / 2),
            (length / 2, nose_width / 2),
            (length / 2 - nose_length, nose_width / 2),
            (-length / 2, width / 2),
        ]
    )
    limit = s3d.extrude("plan_limit", plan, height, both=True)
    return s3d.intersect(part, limit)
