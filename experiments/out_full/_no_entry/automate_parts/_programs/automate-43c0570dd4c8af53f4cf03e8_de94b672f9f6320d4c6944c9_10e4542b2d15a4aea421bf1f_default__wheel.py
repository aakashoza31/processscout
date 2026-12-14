import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=41.24, rx=0, ry=0, rz=0),
    )


def wheel(
    name,
    d=76.2,
    width=25.4,
    inner_d=50.8,
    web_t=7.11,
    bore_d=19.56,
    round_r=5.08,
    web_offset=0.51,
    window_d=22.5,
):
    rim = s3d.tube(name, d, inner_d, width)
    rim = s3d.fillet(rim, round_r, edges="all")
    rim = s3d.at(rim, rx=90, y=width / 2)
    web = s3d.extrude("web", s3d.circle(inner_d), web_t, both=True)
    web = spoke_windows(web, window_d, inner_d / 2, bore_d)
    web = s3d.at(web, rx=90, y=web_offset)
    return s3d.join(rim, web)


def spoke_windows(web, window_d, pitch_r, bore_d):
    s3d.hole(web, window_d, on=s3d.ring(4, pitch_r, start=45))
    s3d.hole(web, bore_d)
    return web
