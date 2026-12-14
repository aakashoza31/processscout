import math

import sand3d as s3d


def press_ram_alone():
    b0 = press_ram_body()
    return s3d.assembly("press_ram_alone", b0)


def press_ram_body():
    return s3d.group(
        "press_ram_body",
        s3d.transform(press_ram("press_ram"), x=0, y=0, z=130, rx=0, ry=0, rz=0),
    )


def press_ram(
    name, w=300, d=85, h=260, t=10, web_w=70, eye_d=15, bore_d=6, eye_length=19.75, eye_z=-13.58
):
    front = -d / 2 + t * 2.5
    back = d / 2
    neck = web_w / 2 + t / 4
    outline = s3d.poly(
        [
            (-w / 2, back),
            (w / 2, back),
            (w / 2, front),
            (w / 4, front),
            (neck, front - t),
            (-neck, front - t),
            (-w / 4, front),
            (-w / 2, front),
        ]
    )
    foot = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    web = rounded_web(web_w, t * 2, h - t, t / 2)
    s3d.at(web, y=front, z=t / 2)
    lip = s3d.at(
        s3d.extrude("side_lips", s3d.rect(web_w + t / 2, t / 2), h - t, both=True),
        y=front + t / 4,
        z=t / 2,
    )
    s3d.join(foot, web, lip)
    return pin_eye(foot, eye_d, bore_d, eye_length, -d / 2 + eye_d / 2, eye_z, front - t)


def rounded_web(width, depth, height, radius):
    return s3d.at(
        s3d.extrude("upright", s3d.rect(depth, height, r=radius), width, both=True), rx=90, rz=90
    )


def pin_eye(ob, diameter, bore, length, y, z, root):
    eye = s3d.at(s3d.extrude("eye", s3d.circle(diameter), length, both=True), ry=90, y=y, z=z)
    bridge = s3d.at(
        s3d.extrude("eye_root", s3d.rect(length, root - y), diameter, both=True),
        y=(root + y) / 2,
        z=z,
    )
    s3d.join(ob, eye, bridge)
    return s3d.hole(ob, bore, on=s3d.Frame((length / 2, y, z), normal=(1, 0, 0)), depth=length)
