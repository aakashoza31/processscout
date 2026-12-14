import math

import sand3d as s3d


def base_shell_alone():
    b0 = base_shell_body()
    return s3d.assembly("base_shell_alone", b0)


def base_shell_body():
    return s3d.group(
        "base_shell_body",
        s3d.transform(base_shell("base_shell"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def base_shell(
    name, w=140, d=110, h=25, radius=15, wall=4, lip=1.5, floor=2, recess=10, rib=3, rib_pitch=77
):
    tray = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    tray = stepped_cavity(tray, w, d, h, radius, wall, lip, floor, recess)
    tray = dividers(tray, w, d, h, wall, floor, recess, rib, rib_pitch)
    return tray


def stepped_cavity(tray, w, d, h, radius, wall, lip, floor, recess):
    corner = radius - wall
    top = s3d.Frame((0, 0, h / 2))
    s3d.pocket(
        tray, s3d.rect(w - 2 * lip, d - 2 * lip, r=radius + wall - lip), depth=recess, on=top
    )
    s3d.pocket(tray, s3d.rect(w - 2 * wall, d - 2 * wall, r=radius), depth=h - floor, on=top)
    return tray


def dividers(tray, w, d, h, wall, floor, recess, rib, pitch):
    bottom = -h / 2 + floor
    height = h - floor - recess
    rails = s3d.extrude("rails", s3d.rect(rib, d - 2 * wall), height)
    rails = s3d.at(rails, on=s3d.grid(2, 1, pitch).move(z=bottom))
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(pitch - rib, rib), height), y=rib / 2, z=bottom)
    return s3d.join(tray, rails, bridge)
