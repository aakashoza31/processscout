import sand3d as s3d
import math


def crank_linkage():
    link_carrier = link_carrier_body()
    rotating_spindle = spindle(link_carrier, "rotating_spindle", x=16.29, y=-0.01, z=10.97)
    return s3d.assembly("crank_linkage", link_carrier, rotating_spindle)


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_spindle = s3d.at(rotating_spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_spindle, frame, kind="continuous")
    return rotating_spindle


def link_carrier_body():
    flange_bushing = s3d.transform(
        flange_bushing_part("link_carrier_flange_bushing"), x=16.29, y=-0.01, z=9.47, rx=0, ry=0, rz=0
    )
    crank_link_piece = s3d.transform(crank_link("link_carrier_crank_link"), x=0.04, y=-0.01, z=3.97, rx=0, ry=0, rz=0)
    return s3d.group("link_carrier", flange_bushing, crank_link_piece)


def rotating_spindle_body(name):
    shaft_collar = s3d.transform(shaft_collar_part(f"{name}_shaft_collar"), x=0, y=0, z=-7, rx=0, ry=0, rz=10)
    drive_spindle_piece = s3d.transform(drive_spindle(f"{name}_drive_spindle"), x=0, y=0, z=7.25, rx=0, ry=0, rz=0)
    return s3d.group(name, shaft_collar, drive_spindle_piece)


def flange_bushing_part(name, bore=8.5, d=15, length=3):
    return tube(name, d=d, length=length, bore=bore)


def shaft_collar_part(name, bore=2, d=12, length=3):
    return tube(name, d=d, length=length, bore=bore)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def crank_link(
    name,
    length=47.5,
    width=20,
    thickness=8,
    small_d=15,
    boss_depth=3,
    large_bore=15.5,
    small_bore=8.5,
    counterbore=12.5,
    lip=1.5,
):
    left_x = (width - length) / 2
    right_x = (length - small_d) / 2
    span = right_x - left_x
    upper_height = thickness - boss_depth
    angle = math.degrees(math.acos((width - small_d) / (2 * span)))
    outline = s3d.poly(
        [
            s3d.arc(center=(left_x, 0), r=width / 2, start=angle, end=360 - angle),
            s3d.arc(center=(right_x, 0), r=small_d / 2, start=-angle, end=angle),
        ]
    )
    link = s3d.at(s3d.extrude(name, outline, upper_height), z=-thickness / 2 + boss_depth)
    boss = s3d.at(s3d.cylinder("boss", width, boss_depth), x=left_x, z=-thickness / 2)
    link = s3d.join(link, boss)
    link = stepped_bores(
        link, left_x, right_x, large_bore, small_bore, counterbore, upper_height - lip, -thickness / 2 + boss_depth
    )
    return link


def stepped_bores(link, left_x, right_x, large_d, small_d, counter_d, counter_depth, underside):
    link = s3d.hole(link, large_d, on=(left_x, 0))
    link = s3d.hole(link, small_d, on=(right_x, 0))
    return s3d.hole(link, counter_d, depth=counter_depth, on=s3d.Frame((right_x, 0, underside), normal=(0, 0, -1)))


def drive_spindle(name, body_d=12, body_h=20, stem_d=8, stem_h=5.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h, both=True), z=2.75)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_h, both=True), z=-10)
    s3d.join(body, stem)
    s3d.hole(body, 2, on=body.face("bottom"), depth=stem_h)
    return body
