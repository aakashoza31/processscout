import math

import sand3d as s3d


def thrust_washer_alone():
    b0 = thrust_washer_body()
    return s3d.assembly("thrust_washer_alone", b0)


def thrust_washer_body():
    return s3d.group(
        "thrust_washer_body",
        s3d.transform(thrust_washer("thrust_washer"), x=0, y=0, z=1.48, rx=0, ry=0, rz=0),
    )


def thrust_washer(name, outer_d=58.05, bore_d=14, thickness=2.778):
    r_outer = outer_d / 2
    r_bore = bore_d / 2
    r_web = 24.12
    z_top = 2.962
    z_inner = z_top - 1.5
    z_low = z_top - thickness
    profile = [
        (r_bore, z_inner),
        (r_web, z_inner),
        (r_outer, z_low),
        (r_outer - 2.05, z_low + 0.89),
        (r_outer - 0.52, z_low + 0.67),
        (r_outer - 0.52, z_top),
        (r_bore, z_top),
    ]
    turned = s3d.revolve(name, profile)
    return s3d.transform(turned, z=-1.48)
