import math

import sand3d as s3d


def fluorescence_port_cap_alone():
    b0 = fluorescence_port_cap_body()
    return s3d.assembly("fluorescence_port_cap_alone", b0)


def fluorescence_port_cap_body():
    return s3d.group(
        "fluorescence_port_cap_body",
        s3d.transform(
            fluorescence_port_cap("fluorescence_port_cap"), x=0, y=0, z=15.06, rx=0, ry=0, rz=0
        ),
    )


def fluorescence_port_cap(
    name, length=9.525, flange_d=27.83, stem_d=21.48, bore_d=15.13, round_r=1.27, stem_length=6.35
):
    half = length / 2
    shoulder = stem_length - half
    outer = flange_d / 2
    bore = bore_d / 2
    profile = s3d.poly(
        [
            (0, half),
            (outer - round_r, half),
            s3d.arc(center=(outer - round_r, half - round_r), r=round_r, start=90, end=0),
            (outer, shoulder + round_r),
            s3d.arc(center=(outer - round_r, shoulder + round_r), r=round_r, start=0, end=-90),
            (stem_d / 2, shoulder),
            (stem_d / 2, -half),
            (bore + round_r, -half),
            (bore, -half + round_r),
            (bore, shoulder - 2 * round_r),
            (bore - 2 * round_r, shoulder),
            (0, shoulder),
        ]
    )
    cap = s3d.revolve(name, profile)
    return s3d.at(cap, ry=90)
