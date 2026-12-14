import math

import sand3d as s3d


def cooling_fan_alone():
    b0 = cooling_fan_body()
    return s3d.assembly("cooling_fan_alone", b0)


def cooling_fan_body():
    return s3d.group(
        "cooling_fan_body",
        s3d.transform(cooling_fan("cooling_fan"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def cooling_fan(
    name,
    diameter=94.82,
    height=13.97,
    blade_count=17,
    blade_outer=33.31,
    blade_inner=30.77,
    blade_pitch_radius=34.66,
    floor_t=1.27,
    hub_d=8.89,
    bore_d=5,
):
    bottom = -height / 2
    floor = s3d.at(s3d.extrude(name, s3d.circle(diameter), floor_t), z=bottom)
    floor = base_openings(floor, diameter)
    blades = curved_vanes(
        blade_count,
        blade_pitch_radius,
        blade_outer,
        blade_inner,
        height - floor_t,
        bottom + floor_t,
    )
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), height - floor_t), z=bottom + floor_t)
    floor = s3d.join(floor, blades, hub)
    return s3d.hole(floor, bore_d)


def curved_vanes(count, radius, outer, inner, height, bottom):
    path = s3d.arc(center=(radius, 0), r=(outer + inner) / 4, start=45, end=125)
    vane = s3d.at(s3d.extrude("vane", s3d.stroke(path, (outer - inner) / 2), height), z=bottom)
    return s3d.at(vane, on=s3d.ring(count, 0))


def base_openings(ob, diameter):
    profile = s3d.poly(
        [
            (diameter * 0.06, 0),
            (diameter * 0.30, 0),
            s3d.arc(center=(0, 0), r=diameter * 0.30, start=0, end=120),
            (-diameter * 0.03, diameter * 0.052),
        ],
        fillet=diameter * 0.065,
    )
    return s3d.pocket(ob, profile, on=s3d.ring(3, 0, start=0))
