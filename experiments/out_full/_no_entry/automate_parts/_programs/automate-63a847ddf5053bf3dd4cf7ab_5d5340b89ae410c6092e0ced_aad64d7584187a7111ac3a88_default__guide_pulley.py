import math

import sand3d as s3d


def guide_pulley_alone():
    b0 = guide_pulley_body()
    return s3d.assembly("guide_pulley_alone", b0)


def guide_pulley_body():
    return s3d.group(
        "guide_pulley_body",
        s3d.transform(guide_pulley("guide_pulley"), x=0, y=0, z=31.39, rx=0, ry=0, rz=0),
    )


def guide_pulley(
    name,
    width=16,
    diameter=58,
    shoulder_radius=7,
    edge_radius=0.5,
    cone_angle=75.96,
    hub_diameter=26,
    bore_diameter=7,
    bore_depth=6.75,
    bolt_diameter=5,
    bolt_depth=1.5,
    bolt_radius=9,
):
    radius = diameter / 2
    root_radius = radius - shoulder_radius
    tangent_radius = root_radius + shoulder_radius * math.cos(math.radians(cone_angle))
    tangent_x = -width / 2 + (tangent_radius - hub_diameter / 2) / math.tan(
        math.radians(cone_angle)
    )
    shoulder_x = tangent_x + shoulder_radius * math.sin(math.radians(cone_angle))
    profile = s3d.poly(
        [
            (0, -width / 2),
            (hub_diameter / 2, -width / 2),
            (tangent_radius, tangent_x),
            s3d.arc(center=(root_radius, shoulder_x), r=shoulder_radius, start=-cone_angle, end=0),
            (radius, width / 2 - edge_radius),
            s3d.arc(
                center=(radius - edge_radius, width / 2 - edge_radius),
                r=edge_radius,
                start=0,
                end=90,
            ),
            (0, width / 2),
        ]
    )
    pulley = s3d.at(s3d.revolve(name, profile), ry=90)
    return hub_bores(
        pulley, width, bore_diameter, bore_depth, bolt_diameter, bolt_depth, bolt_radius
    )


def hub_bores(pulley, width, bore_diameter, bore_depth, bolt_diameter, bolt_depth, bolt_radius):
    front = s3d.Frame(origin=(-width / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(pulley, bore_diameter, depth=bore_depth, on=front)
    s3d.hole(pulley, bolt_diameter, depth=bolt_depth, on=s3d.ring(4, bolt_radius, on=front))
    return pulley
