import math

import sand3d as s3d


def flared_nozzle_alone():
    b0 = flared_nozzle_body()
    return s3d.assembly("flared_nozzle_alone", b0)


def flared_nozzle_body():
    return s3d.group(
        "flared_nozzle_body",
        s3d.transform(flared_nozzle("flared_nozzle"), x=0, y=0, z=231.26, rx=0, ry=0, rz=0),
    )


def flared_nozzle(
    name,
    body_d=88.1,
    inlet_d=64.77,
    inlet_l=406.4,
    neck_d=109.16,
    bore_d=76.2,
    neck_l=114.3,
    barrel_d=180.51,
    throat_d=143.46,
    barrel_l=103.7,
    outlet_d=255.02,
    mouth_d=222.06,
    flare_l=53.24,
    cone_l=46.26,
    axis_z=-103.75,
    inlet_y=-120.63,
    inlet_z=33.26,
):
    start = 0.02 - neck_l / 2
    shoulder = start + neck_l
    barrel = shoulder + cone_l
    lip = barrel + barrel_l
    end = lip + flare_l
    profile = s3d.poly(
        [
            (bore_d / 2, start),
            (neck_d / 2, start),
            (neck_d / 2, shoulder),
            (barrel_d / 2, barrel),
            (barrel_d / 2, lip),
            (outlet_d / 2, end),
            (mouth_d / 2, end),
            (147.54 / 2, lip),
            (throat_d / 2, barrel),
            (bore_d / 2, shoulder),
        ]
    )
    nozzle = s3d.at(s3d.revolve(name, profile), rx=-90, z=axis_z)
    stem = make_inlet("inlet", body_d, inlet_d, inlet_l)
    s3d.at(stem, rx=-150, y=inlet_y, z=inlet_z)
    return s3d.join(nozzle, stem)


def make_inlet(name, d, bore, length):
    stem = s3d.extrude(name, s3d.circle(d), length, both=True)
    return s3d.hole(stem, bore)
