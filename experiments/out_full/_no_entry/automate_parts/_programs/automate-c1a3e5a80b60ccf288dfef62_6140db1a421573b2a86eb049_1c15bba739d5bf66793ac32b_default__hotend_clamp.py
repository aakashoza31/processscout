import math

import sand3d as s3d


def hotend_clamp_alone():
    b0 = hotend_clamp_body()
    return s3d.assembly("hotend_clamp_alone", b0)


def hotend_clamp_body():
    return s3d.group(
        "hotend_clamp_body",
        s3d.transform(hotend_clamp("hotend_clamp"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def hotend_clamp(name, w=24, d=10, t=6, mount_d=3, bore_d=12):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), z=-t / 2)
    s3d.hole(body, mount_d, on=s3d.grid(2, 1, w - 2 * 3, 0).turn(rx=90), depth=d)
    notch = s3d.at(s3d.cylinder("bore", bore_d, t), y=d / 2, z=-t / 2)
    s3d.cut(body, notch)
    return body
