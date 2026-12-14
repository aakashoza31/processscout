import math

import sand3d as s3d


def pole_coupler_alone():
    b0 = pole_coupler_body()
    return s3d.assembly("pole_coupler_alone", b0)


def pole_coupler_body():
    return s3d.group(
        "pole_coupler_body",
        s3d.transform(pole_coupler("pole_coupler"), x=0, y=0, z=25.41, rx=0, ry=0, rz=0),
    )


def pole_coupler(
    name,
    diameter=30,
    height=50.82,
    sleeve_h=30,
    bore_d=25,
    floor=5,
    lug_d=20,
    lug_t=2.5,
    pitch=5,
    pin_d=5,
    rim_r=1,
):
    top = height / 2
    base = top - sleeve_h
    sleeve = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), sleeve_h, both=True), z=top - sleeve_h / 2
    )
    s3d.hole(sleeve, bore_d, depth=sleeve_h - floor, on=s3d.Frame((0, 0, top)))
    s3d.fillet(sleeve, rim_r, edges="bottom")
    lugs = coupler_lugs(lug_d, lug_t, pitch, pin_d, base)
    return s3d.join(sleeve, lugs)


def coupler_lugs(d, t, pitch, pin_d, top):
    r = d / 2
    profile = s3d.poly(
        [(-r, r), (r, r), (r, 0), s3d.arc(center=(0, 0), r=r, start=0, end=-180), (-r, r)]
    )
    lug = s3d.extrude("lug", profile, t, both=True)
    s3d.hole(lug, pin_d)
    lug = s3d.at(lug, rx=90, z=top - r)
    return s3d.at(lug, on=s3d.grid(1, 3, 0, pitch), y=-t / 2)
