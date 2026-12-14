import sand3d as s3d
import math


def linkage_mechanism():
    fixed_link = fixed_link_body()
    rotating_link = crank_arm(fixed_link, "rotating_link", x=0.46, y=-12.86, z=34.75, rz=-25.43)
    return s3d.assembly("linkage_mechanism", fixed_link, rotating_link)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_link = s3d.at(rotating_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_link, frame, kind="continuous")
    return rotating_link


def fixed_link_body():
    link_bar_1 = s3d.transform(link_bar("link_bar_1"), x=-6.81, y=-9.41, z=31.65, rz=-25.43)
    link_bar_3 = s3d.transform(link_bar("link_bar_3"), x=6.83, y=25.44, z=3.93, rz=20.77)
    return s3d.group("fixed_link", link_bar_1, link_bar_3)


def rotating_link_body(name):
    pivot_pin = s3d.transform(pivot_pin_part(f"{name}_pivot_pin"), x=0, y=0, z=-7.5)
    split_bushing = s3d.transform(
        split_bushing_part(f"{name}_split_bushing"), x=6.91, y=-14.54, z=-17.97, rx=180, rz=115.43
    )
    link_bar_piece = s3d.transform(link_bar(f"{name}_link_bar"), x=3.46, y=-7.27, z=-11.9, rz=-64.57)
    return s3d.group(name, pivot_pin, split_bushing, link_bar_piece)


def link_bar(name, w=30.3, d=11.4, t=7.8, bore=6.2, pitch=8.05, end_bore=5.2):
    body = s3d.extrude(name, s3d.rect(w, d, r=d / 2), t, both=True)
    s3d.hole(body, bore)
    s3d.hole(body, end_bore, on=s3d.grid(2, 1, 2 * pitch))
    s3d.hole(body, end_bore + 1, depth=0.8, on=s3d.grid(2, 1, 2 * pitch))
    return body


def pivot_pin_part(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 15.0, both=True))


def split_bushing_part(name, length=9.62, bore=3.35, body_d=4.75, flange_d=6, flange_h=0.77, lower_d=4.9, lower_h=1.83):
    body = s3d.extrude(name, s3d.circle(body_d), length, both=True)
    s3d.hole(body, bore)
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_h, both=True), z=-2.59)
    lower = s3d.at(s3d.extrude("lower", s3d.circle(lower_d), lower_h, both=True), z=-3.89)
    lip = s3d.at(s3d.extrude("lip", s3d.circle(5.15), 0.21, both=True), z=4.705)
    s3d.join(body, flange, lower, lip)
    s3d.hole(body, bore)
    split = s3d.extrude("split", s3d.rect(0.47, 8), 5.5)
    split = s3d.at(split, z=2.1)
    s3d.cut(body, split)
    return body
