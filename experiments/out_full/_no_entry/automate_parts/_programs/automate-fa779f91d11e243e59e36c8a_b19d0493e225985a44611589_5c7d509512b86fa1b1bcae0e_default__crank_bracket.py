import math

import sand3d as s3d


def crank_bracket_alone():
    b0 = crank_bracket_body()
    return s3d.assembly("crank_bracket_alone", b0)


def crank_bracket_body():
    return s3d.group(
        "crank_bracket_body",
        s3d.transform(crank_bracket("crank_bracket"), x=0, y=0, z=24, rx=0, ry=0, rz=0),
    )


def crank_bracket(
    name, shaft_d=48, shaft_len=40, bore_d=8, web_width=30, web_height=20, web_length=30
):
    radius = shaft_d / 2
    angle = math.degrees(math.asin(web_height / shaft_d))
    chord_half = math.sqrt(radius**2 - (web_height / 2) ** 2)
    cap_profile = s3d.poly(
        [
            (chord_half, web_height / 2),
            s3d.arc(center=(0, 0), r=radius, start=angle, end=180 - angle),
            (-chord_half, web_height / 2),
        ]
    )
    cap = s3d.at(s3d.extrude("cap", cap_profile, shaft_len, both=True), rx=90)
    lower = s3d.transform(s3d.copy(cap), mirror="z")
    web = s3d.extrude(name, s3d.rect(web_width, web_length), web_height, both=True)
    body = s3d.join(web, cap, lower)
    return axle_bore(body, bore_d, web_length)


def axle_bore(body, diameter, length):
    return s3d.hole(body, diameter, on=s3d.Frame(origin=(0, -length / 2, 0), normal=(0, -1, 0)))
