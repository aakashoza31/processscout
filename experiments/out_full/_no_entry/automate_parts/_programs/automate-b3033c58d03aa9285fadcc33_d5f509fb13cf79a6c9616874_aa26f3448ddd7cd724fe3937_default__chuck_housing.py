import math

import sand3d as s3d


def chuck_housing_alone():
    b0 = chuck_housing_body()
    return s3d.assembly("chuck_housing_alone", b0)


def chuck_housing_body():
    return s3d.group(
        "chuck_housing_body",
        s3d.transform(chuck_housing("chuck_housing"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def chuck_housing(
    name,
    diameter=70,
    thickness=15,
    rim_bore=66,
    hub_bore=25,
    web_height=6,
    scallop_d=34.41,
    scallop_radius=34.7,
    end_d=12,
    end_radius=27,
    screw_d=5.75,
    bevel=1,
):
    body = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(body, rim_bore)
    web = s3d.at(s3d.extrude("web", s3d.circle(rim_bore + bevel), web_height), z=-thickness / 2)
    opening = window_profile(rim_bore / 2, scallop_d / 2, scallop_radius, end_d / 2, end_radius)
    tools = s3d.at(
        s3d.extrude("windows", opening, web_height + 2 * bevel),
        on=s3d.ring(3, 0),
        z=-thickness / 2 - bevel,
    )
    s3d.cut(web, tools)
    s3d.hole(web, hub_bore)
    s3d.chamfer(web, bevel, edges="top bottom")
    s3d.hole(web, screw_d, on=s3d.ring(3, diameter / 4, start=90))
    s3d.join(body, web)
    return body


def window_profile(outer_r, scallop_r, scallop_pitch, end_r, end_pitch):
    a = 240
    inner_r = scallop_pitch - scallop_r
    delta = math.degrees(
        math.acos(
            (scallop_pitch**2 + end_pitch**2 - (scallop_r + end_r) ** 2)
            / (2 * scallop_pitch * end_pitch)
        )
    )
    b = a - delta
    cx = scallop_pitch * math.cos(math.radians(a))
    cy = scallop_pitch * math.sin(math.radians(a))
    ex = end_pitch * math.cos(math.radians(b))
    ey = end_pitch * math.sin(math.radians(b))
    t = math.degrees(math.atan2(ey - cy, ex - cx))
    return s3d.poly(
        [
            s3d.arc(center=(0, 0), r=inner_r, start=540 - a, end=a),
            s3d.arc(center=(cx, cy), r=scallop_r, start=a - 180, end=t),
            s3d.arc(center=(ex, ey), r=end_r, start=t - 180, end=b - 360),
            s3d.arc(center=(0, 0), r=outer_r, start=b, end=540 - b),
            s3d.arc(center=(-ex, ey), r=end_r, start=540 - b, end=360 - t),
            s3d.arc(center=(-cx, cy), r=scallop_r, start=180 - t, end=360 - a),
        ]
    )
