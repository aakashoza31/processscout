import math

import sand3d as s3d


def end_cap_alone():
    b0 = end_cap_body()
    return s3d.assembly("end_cap_alone", b0)


def end_cap_body():
    return s3d.group(
        "end_cap_body",
        s3d.transform(end_cap("end_cap"), x=0, y=0, z=75, rx=0, ry=0, rz=0),
    )


def end_cap(name, d=558.8, h=150, thickness=14, knuckle=50, knuckle_d=458.8, sphere_d=1117.6):
    radius = sphere_d / 2
    centre_z = radius - h / 2
    ring_r = knuckle_d / 2
    centre_knuckle_z = centre_z - math.sqrt((radius - knuckle) ** 2 - ring_r**2)
    tangent_angle = math.degrees(math.atan2(centre_knuckle_z - centre_z, ring_r))
    profile = s3d.poly(
        [
            (0, -h / 2),
            s3d.arc(center=(0, centre_z), r=radius, start=-90, end=tangent_angle),
            s3d.arc(center=(ring_r, centre_knuckle_z), r=knuckle, start=tangent_angle, end=0),
            (d / 2, h / 2),
            (d / 2 - thickness, h / 2),
            (d / 2 - thickness, centre_knuckle_z),
            s3d.arc(
                center=(ring_r, centre_knuckle_z), r=knuckle - thickness, start=0, end=tangent_angle
            ),
            s3d.arc(center=(0, centre_z), r=radius - thickness, start=tangent_angle, end=-90),
            (0, -h / 2),
        ]
    )
    return s3d.revolve(name, profile)
