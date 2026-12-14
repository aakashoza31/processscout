import math

import sand3d as s3d


def phone_case_alone():
    b0 = phone_case_body()
    return s3d.assembly("phone_case_alone", b0)


def phone_case_body():
    return s3d.group(
        "phone_case_body",
        s3d.transform(phone_case("phone_case"), x=0, y=0, z=5.62, rx=0, ry=0, rz=0),
    )


def phone_case(name, w=73.38, l=143.93, h=11.25):
    corner = w * 0.22
    wall = h * 0.16
    floor = h * 0.16
    shell = s3d.extrude(name, s3d.rect(w, l, r=corner), h, both=True)
    cavity = s3d.extrude(
        "cavity", s3d.rect(w - 2 * wall, l - 2 * wall, r=corner - wall), h - floor, both=True
    )
    cavity = s3d.at(cavity, z=floor / 2)
    shell = s3d.cut(shell, cavity)
    camera = s3d.extrude("camera_cut", s3d.rect(w * 0.31, l * 0.09, r=2), h + 2, both=True)
    camera = s3d.at(camera, x=w * 0.27, y=l * 0.40)
    shell = s3d.cut(shell, camera)
    return shell
