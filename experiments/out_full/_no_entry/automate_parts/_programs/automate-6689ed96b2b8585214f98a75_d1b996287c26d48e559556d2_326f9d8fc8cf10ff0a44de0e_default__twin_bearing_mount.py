import math

import sand3d as s3d


def twin_bearing_mount_alone():
    b0 = twin_bearing_mount_body()
    return s3d.assembly("twin_bearing_mount_alone", b0)


def twin_bearing_mount_body():
    return s3d.group(
        "twin_bearing_mount_body",
        s3d.transform(twin_bearing_mount("twin_bearing_mount"), x=0, y=0, z=33.8, rx=0, ry=0, rz=0),
    )


def twin_bearing_mount(
    name,
    plate_w=160,
    plate_d=100,
    plate_t=10,
    boss_x=25,
    boss_d=39.95,
    boss_h=35,
    bottom=-31.3,
    recess=2,
    rib_w=7,
    bore_d=17,
    bore_top=14.17,
):
    top = bottom + plate_t
    boss_base = top - recess
    plate = s3d.at(s3d.extrude(name, s3d.rect(plate_w, plate_d, r=plate_d / 2), plate_t), z=bottom)
    plate = plate_panels(plate, plate_w, plate_d, top, recess, boss_x, boss_d, rib_w)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(boss_d), boss_h, taper=3), x=boss_x, z=boss_base)
    other = s3d.transform(s3d.copy(boss), mirror="x")
    plate = s3d.join(plate, boss, other)
    rib = sloping_rib(
        "rib",
        boss_d / 2,
        plate_w / 2 - boss_x - plate_t,
        boss_base,
        boss_base + boss_h - recess,
        rib_w,
    )
    rib = s3d.transform(rib, x=boss_x)
    plate = s3d.join(plate, rib, s3d.transform(s3d.copy(rib), mirror="x"))
    cross = sloping_rib(
        "cross",
        boss_d / 2,
        plate_d / 2 - plate_t - rib_w,
        boss_base,
        boss_base + boss_h - recess,
        rib_w,
    )
    cross = s3d.transform(cross, rz=90, x=boss_x)
    crosses = s3d.join(cross, s3d.transform(s3d.copy(cross), mirror="y"))
    plate = s3d.join(plate, crosses, s3d.transform(s3d.copy(crosses), mirror="x"))
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(boss_x * 2, rib_w), boss_h - recess), z=boss_base
    )
    plate = s3d.join(plate, bridge)
    bore = s3d.at(s3d.cone("bore", bore_d, boss_h, d2=bore_top), x=boss_x, z=bottom + recess)
    flare = s3d.at(s3d.cone("entry", bore_d + recess * 2, recess, d2=bore_d), x=boss_x, z=bottom)
    tool = s3d.join(bore, flare)
    plate = s3d.cut(plate, tool, s3d.transform(s3d.copy(tool), mirror="x"))
    s3d.hole(plate, 6, on=s3d.grid(2, 2, boss_x * 2, 82).move(z=top))
    s3d.hole(plate, 6, on=s3d.grid(2, 1, 142).move(z=top))
    return plate


def sloping_rib(name, radius, reach, base, top, width):
    outline = s3d.poly([(0, base), (reach, base), (radius - width / 2, top), (0, top)])
    return s3d.transform(s3d.extrude(name, outline, width, both=True), rx=90)


def plate_panels(plate, w, d, top, depth, spacing, boss_d, rib_w):
    inset = 5
    tool = s3d.at(
        s3d.extrude("panels", s3d.rect(w - inset * 2, d - inset * 2, r=d / 2 - inset), depth),
        z=top - depth,
    )
    keep = s3d.at(
        s3d.extrude("boss_border", s3d.circle(boss_d + depth * 2), depth * 2),
        on=s3d.grid(2, 1, spacing * 2),
        z=top - depth,
    )
    longitudinal = s3d.at(
        s3d.extrude("rib_border", s3d.rect(w, rib_w + depth), depth * 2), z=top - depth
    )
    transverse = s3d.at(
        s3d.extrude("rib_border", s3d.rect(rib_w + depth, d), depth * 2),
        on=s3d.grid(2, 1, spacing * 2),
        z=top - depth,
    )
    holes = s3d.at(
        s3d.extrude("hole_border", s3d.circle(14), depth * 2),
        on=s3d.grid(2, 2, spacing * 2, 82),
        z=top - depth,
    )
    tool = s3d.cut(tool, keep, longitudinal, transverse, holes)
    return s3d.cut(plate, tool)
