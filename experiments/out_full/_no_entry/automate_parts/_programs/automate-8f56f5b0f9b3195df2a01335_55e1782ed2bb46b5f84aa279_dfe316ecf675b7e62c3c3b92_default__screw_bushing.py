import math

import sand3d as s3d


def screw_bushing_alone():
    b0 = screw_bushing_body()
    return s3d.assembly("screw_bushing_alone", b0)


def screw_bushing_body():
    return s3d.group(
        "screw_bushing_body",
        s3d.transform(screw_bushing("screw_bushing"), x=0, y=0, z=7.04, rx=0, ry=0, rz=0),
    )


def screw_bushing(name, outer_d=13.02, bore_d=12.02, length=9.89, bend_r=1, lip_d=9.59):
    profile = rolled_section(outer_d / 2, bore_d / 2, length / 2, bend_r, lip_d / 2)
    sleeve = s3d.revolve(name, profile)
    return s3d.at(sleeve, rx=90)


def rolled_section(ro, ri, half_length, bend, lip_radius):
    wall = ro - ri
    shoulder = ro - bend
    end = half_length - bend
    inner_bend = bend - wall
    curl = wall / 2
    return s3d.poly(
        [
            (ro, -end),
            (ro, end),
            s3d.arc(center=(shoulder, end), r=bend, start=0, end=90),
            (lip_radius, half_length),
            s3d.arc(center=(lip_radius, half_length - curl), r=curl, start=90, end=270),
            (shoulder, half_length - wall),
            s3d.arc(center=(shoulder, end), r=inner_bend, start=90, end=0),
            (ri, -end),
            s3d.arc(center=(shoulder, -end), r=inner_bend, start=0, end=-90),
            (lip_radius, -half_length + wall),
            s3d.arc(center=(lip_radius, -half_length + curl), r=curl, start=90, end=270),
            (shoulder, -half_length),
            s3d.arc(center=(shoulder, -end), r=bend, start=270, end=360),
        ]
    )
