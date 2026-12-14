import math

import sand3d as s3d


def nose_cone_alone():
    b0 = nose_cone_body()
    return s3d.assembly("nose_cone_alone", b0)


def nose_cone_body():
    return s3d.group(
        "nose_cone_body",
        s3d.transform(nose_cone("nose_cone"), x=0, y=0, z=63.66, rx=0, ry=0, rz=0),
    )


def nose_cone(
    name, length=127.32, base_d=52.32, skirt_h=25.4, skirt_d=47.24, wall=0.79, cap_wall=0.25
):
    radius = base_d / 2
    shoulder = -length / 2 + skirt_h
    height = length - skirt_h
    rho = (height * height + radius * radius) / (2 * radius)
    angle = math.degrees(math.atan2(height, rho - radius))
    outer = s3d.arc(center=(radius - rho, shoulder), r=rho, start=0, end=angle)
    inner_r = radius - cap_wall
    inner_h = height - cap_wall
    inner_rho = (inner_h * inner_h + inner_r * inner_r) / (2 * inner_r)
    inner_angle = math.degrees(math.atan2(inner_h, inner_rho - inner_r))
    inner = s3d.arc(center=(inner_r - inner_rho, shoulder), r=inner_rho, start=inner_angle, end=0)
    outline = s3d.poly(
        [(radius, shoulder), outer, (0, length / 2 - cap_wall), inner, (inner_r, shoulder)]
    )
    nose = s3d.revolve(name, outline)
    skirt = mounting_skirt(skirt_d, base_d, skirt_h, wall, shoulder)
    diaphragm = s3d.at(s3d.cylinder("diaphragm", base_d, cap_wall), z=shoulder - cap_wall)
    return s3d.join(nose, skirt, diaphragm)


def mounting_skirt(bottom_d, top_d, height, wall, top_z):
    outline = [
        (bottom_d / 2, top_z - height),
        (top_d / 2, top_z),
        (top_d / 2 - wall, top_z),
        (bottom_d / 2 - wall, top_z - height),
    ]
    return s3d.revolve("mounting skirt", outline)
