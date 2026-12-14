import math

import sand3d as s3d


def left_clamp_lug_alone():
    b0 = left_clamp_lug_body()
    return s3d.assembly("left_clamp_lug_alone", b0)


def left_clamp_lug_body():
    return s3d.group(
        "left_clamp_lug_body",
        s3d.transform(left_clamp_lug("left_clamp_lug"), x=0, y=0, z=8.38, rx=0, ry=0, rz=0),
    )


def left_clamp_lug(
    name,
    length=75,
    wall=0.5,
    bend_d=100,
    curl_d=11,
    bend_y=-33.91,
    bend_z=38.29,
    curl_y=10.77,
    curl_z=2.88,
    bend_start=-70,
    bend_angle=20,
    curl_start=130,
    curl_angle=220,
):
    profile = lug_section(
        wall,
        bend_d / 2,
        curl_d / 2,
        (bend_y, bend_z),
        (curl_y, curl_z),
        bend_start,
        bend_angle,
        curl_start,
        curl_angle,
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)


def lug_section(t, r, R, c, C, a, s, b, v):
    def point(center, radius, angle):
        return (
            center[0] + radius * math.cos(math.radians(angle)),
            center[1] + radius * math.sin(math.radians(angle)),
        )

    return s3d.poly(
        [
            point(c, r, a),
            s3d.arc(center=c, r=r, start=a, end=a + s),
            point(C, R - t, b),
            s3d.arc(center=C, r=R - t, start=b, end=b - v),
            point(C, R, b - v),
            s3d.arc(center=C, r=R, start=b - v, end=b),
            point(c, r - t, a + s),
            s3d.arc(center=c, r=r - t, start=a + s, end=a),
        ]
    )
