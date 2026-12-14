import math
import sand3d as s3d


def toy_brick_mechanism():
    brick_carrier = brick_carrier_body()
    rotating_platform = turntable(brick_carrier, "rotating_platform", x=-10.9, y=8.7, z=29.1, rz=138.5)
    sliding_bar_carriage = slider(
        rotating_platform, "sliding_bar_carriage", x=17.86, y=21.01, z=-24.1, ry=90, rz=-138.5
    )
    return s3d.assembly("toy_brick_mechanism", brick_carrier, rotating_platform, sliding_bar_carriage)


def turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_platform = s3d.at(rotating_platform_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_platform, frame, kind="continuous")
    return rotating_platform


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_bar_carriage = s3d.at(sliding_bar_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_bar_carriage, frame, kind="prismatic", range=(-99.8, 0))
    return sliding_bar_carriage


def brick_carrier_body():
    technic_brick_piece = s3d.transform(technic_brick("technic_brick_piece"), x=-0.56, y=20.38, z=34.8, rz=-41.5)
    two_by_two_plate_piece = s3d.transform(
        two_by_two_plate("two_by_two_plate_piece"), x=12.36, y=34.99, z=41.2, rz=-41.5
    )
    return s3d.group("brick_carrier", technic_brick_piece, two_by_two_plate_piece)


def rotating_platform_body(name):
    two_by_two_brick_piece = s3d.transform(
        two_by_two_brick(f"{name}_two_by_two_brick"), x=0.34, y=5.51, z=-18.4, rz=41.5
    )
    studded_baseplate_piece = s3d.transform(
        studded_baseplate(f"{name}_studded_baseplate"), x=4.94, y=35.62, z=-26.6, rz=41.5
    )
    return s3d.group(name, two_by_two_brick_piece, studded_baseplate_piece)


def sliding_bar_carriage_body(name):
    piece = s3d.transform(spacer_bar(f"{name}_piece"), x=3.4, y=-46.8, z=88.15, ry=-90)
    return s3d.group(name, piece)


def technic_brick(
    name,
    w=7.8,
    l=46.8,
    h=11.4,
    stud_h=1.8,
    wall=1.4,
    stud_d=4.8,
    stud_bore=3.6,
    bore_d=5.4,
    sleeve_d=7,
    rim_d=6.4,
    rim_depth=0.4,
    support_d=2.8,
    support_h=2.39,
):
    top = h / 2 - stud_h
    bottom = -h / 2
    axis_z = top - w / 2 - rim_depth / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, l), h - stud_h, both=True), z=-stud_h / 2)
    body = s3d.shell(body, wall, open="bottom")
    sleeves = s3d.at(
        s3d.extrude("sleeve", s3d.circle(sleeve_d), w - 2 * wall, both=True),
        ry=90,
        on=s3d.grid(1, 5, 0, w).move(z=axis_z),
    )
    supports = s3d.at(s3d.cylinder("support", support_d, support_h), on=s3d.grid(1, 5, 0, w).move(z=bottom))
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=s3d.grid(1, 6, 0, w).move(z=top))
    body = s3d.join(body, sleeves, supports, studs)
    body = transverse_bores(body, w, bore_d, rim_d, rim_depth, axis_z)
    body = stud_holes(body, w, stud_bore, stud_h, h / 2)
    return body


def transverse_bores(body, pitch, diameter, rim_d, rim_depth, z):
    side = s3d.Frame((pitch / 2, 0, z), normal=(1, 0, 0), up=(0, 0, 1))
    body = s3d.hole(body, diameter, on=s3d.grid(5, 1, pitch, 0, on=side), cbore=(rim_d, rim_depth))
    reverse = s3d.Frame((-pitch / 2, 0, z), normal=(-1, 0, 0), up=(0, 0, 1))
    return s3d.hole(body, rim_d, on=s3d.grid(5, 1, pitch, 0, on=reverse), depth=rim_depth)


def stud_holes(body, pitch, diameter, depth, top):
    return s3d.hole(body, diameter, depth=depth, on=s3d.grid(1, 6, 0, pitch).move(z=top))


def spacer_bar(
    name,
    length=31.2,
    width=7.8,
    height=3.2,
    bore_d=1.2,
    boss_d=2.8,
    pitch=7.8,
    wall=1.4,
    recess=0.2,
    lip_height=0.4,
    cavity_depth=1.8,
):
    body = s3d.at(s3d.extrude(name, s3d.rect(length, width), height - lip_height, both=True), z=lip_height / 2)
    rim = s3d.at(s3d.extrude("lower_rim", s3d.rect(length - 2 * recess, width - 2 * recess), lip_height), z=-height / 2)
    s3d.join(body, rim)
    underside_cavity(body, length - 2 * wall, width - 2 * wall, height, cavity_depth)
    blind_bosses(body, boss_d, bore_d, pitch, height, cavity_depth)
    return body


def underside_cavity(body, length, width, height, depth):
    return s3d.pocket(body, s3d.rect(length, width), depth=depth, on=s3d.bbox(body, "-Z"))


def blind_bosses(body, diameter, bore, pitch, height, depth):
    bosses = s3d.at(s3d.cylinder("boss", diameter, depth), on=s3d.grid(3, 1, pitch), z=-height / 2)
    s3d.join(body, bosses)
    s3d.hole(body, bore, depth=depth, on=s3d.grid(3, 1, pitch, on=s3d.bbox(body, "-Z")))
    return body


def two_by_two_brick(
    name,
    w=15.6,
    d=15.6,
    h=11.4,
    stud_d=4.8,
    stud_h=1.8,
    wall=1.4,
    tube_d=6,
    bore_d=5,
    pitch_r=5.52,
    recess_d=2.8,
    recess_depth=0.9,
):
    body_h = h - stud_h
    cavity_h = body_h - wall
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), body_h, both=True), z=-stud_h / 2)
    base = s3d.shell(base, wall, open="bottom")
    tube = s3d.at(s3d.tube("center_tube", tube_d, bore_d, cavity_h), z=-h / 2)
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=s3d.ring(4, pitch_r, start=45), z=h / 2 - stud_h)
    base = s3d.join(base, tube, studs)
    return underside_recesses(base, pitch_r, -h / 2 + cavity_h, recess_d, recess_depth)


def underside_recesses(ob, radius, roof_z, diameter, depth):
    underside = s3d.Frame(origin=(0, 0, roof_z), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=underside))


def studded_baseplate(name, w=54.6, d=46.8, t=5, pitch=7.8, wall=1.4, stud_d=4.8, relief=1.8, tube_d=6, tube_bore=5):
    web_top = t / 2 - relief
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), t - relief), z=-t / 2)
    base = underside_shell(base, w, d, wall, relief, -t / 2)
    studs = s3d.at(s3d.cylinder("stud", stud_d, relief), on=s3d.grid(7, 6, pitch, pitch), z=web_top)
    base = s3d.join(base, studs)
    base = underside_tubes(base, tube_d, tube_bore, relief, pitch, -t / 2)
    base = stud_recesses(base, stud_d - 2 * wall / 2, relief / 2, pitch, web_top - wall)
    return base


def underside_shell(base, w, d, wall, depth, bottom):
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), depth), z=bottom)
    return s3d.cut(base, cavity)


def underside_tubes(base, diameter, bore, height, pitch, bottom):
    tube = s3d.cylinder("support tube", diameter, height)
    tube = s3d.hole(tube, bore)
    tubes = s3d.at(tube, on=s3d.grid(6, 5, pitch, pitch), z=bottom)
    return s3d.join(base, tubes)


def stud_recesses(base, diameter, depth, pitch, z):
    frame = s3d.Frame((0, 0, z), normal=(0, 0, -1))
    return s3d.hole(base, diameter, depth=depth, on=s3d.grid(7, 6, pitch, pitch, on=frame))


def two_by_two_plate(
    name,
    width=15.6,
    height=5,
    thickness=3.2,
    stud_d=4.8,
    stud_h=1.8,
    wall=1.4,
    bore_d=5,
    tube_d=6,
    recess_d=2.8,
    recess_depth=0.9,
):
    bottom = -height / 2
    top = bottom + thickness
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, width), thickness), z=bottom)
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=s3d.grid(2, 2, width / 2, width / 2), z=top)
    plate = s3d.join(plate, studs)
    plate = underside_pocket(plate, width - 2 * wall, stud_h, bottom)
    tube = s3d.at(s3d.cylinder("central_tube", tube_d, stud_h), z=bottom)
    plate = s3d.join(plate, tube)
    plate = s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, top)))
    plate = two_by_two_plate_stud_recesses(plate, recess_d, recess_depth, width / 2, bottom + stud_h)
    return plate


def underside_pocket(plate, width, depth, bottom):
    return s3d.pocket(plate, s3d.rect(width, width), depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))


def two_by_two_plate_stud_recesses(plate, diameter, depth, pitch, ceiling):
    frames = s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((0, 0, ceiling), normal=(0, 0, -1)))
    return s3d.hole(plate, diameter, depth=depth, on=frames)
