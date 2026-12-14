import math

import sand3d as s3d


def tube_end_cap_alone():
    b0 = tube_end_cap_body()
    return s3d.assembly("tube_end_cap_alone", b0)


def tube_end_cap_body():
    return s3d.group(
        "tube_end_cap_body",
        s3d.transform(tube_end_cap("tube_end_cap"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def tube_end_cap(
    name, body_d=34.92, bore_d=29.93, flange_d=42.16, body_h=25, flange_h=10, total_h=35
):
    z_bottom = -total_h / 2
    z_shoulder = z_bottom + body_h
    z_top = total_h / 2
    r_body = body_d / 2
    r_bore = bore_d / 2
    r_flange = flange_d / 2
    r_top = r_body * 0.95
    profile = [
        (r_bore, z_bottom),
        (r_body, z_bottom),
        (r_body, z_shoulder),
        (r_flange, z_shoulder),
        (r_flange, z_shoulder + flange_h * 0.48),
        (r_top, z_top),
        (0, z_top),
        (0, z_shoulder),
        (r_bore, z_shoulder),
    ]
    return s3d.revolve(name, profile)
