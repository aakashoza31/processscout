import math
import sand3d as s3d


def sliding_brick_assembly():
    main_structure = main_structure_body()
    sliding_carriage = carriage(main_structure, "sliding_carriage", x=50.68, y=15.62, z=11.43)
    return s3d.assembly("sliding_brick_assembly", main_structure, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(0, 12.8))
    s3d.joint(f"{name}_spin", sliding_carriage, frame, kind="continuous")
    return sliding_carriage


def main_structure_body():
    perforated_brick_strip_piece = s3d.transform(
        perforated_brick_strip("main_structure_perforated_brick_strip"), x=-3.92, y=11.72, z=12.13
    )
    five_stud_brick_piece = s3d.transform(five_stud_brick("main_structure_five_stud_brick"), x=-54.62, y=0.02, z=5.73)
    long_stud_brick_piece = s3d.transform(long_stud_brick("main_structure_long_stud_brick"), x=-23.42, y=11.72, z=18.53)
    fixed_pivot_brick_piece = s3d.transform(
        fixed_pivot_brick("main_structure_fixed_pivot_brick"), x=7.78, y=3.92, z=5.73
    )
    return s3d.group(
        "main_structure",
        perforated_brick_strip_piece,
        five_stud_brick_piece,
        long_stud_brick_piece,
        fixed_pivot_brick_piece,
    )


def sliding_carriage_body(name):
    piece = s3d.transform(sliding_pivot_brick(f"{name}_piece"), x=3.9, y=-3.9, z=-5.7)
    return s3d.group(name, piece)


def sliding_pivot_brick(name, w=15.6, d=15.6, h=11.4, stud_d=4.8, stud_h=1.8, pitch_r=5.52):
    base_h = h - stud_h
    base_z = -stud_h / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d), base_h, both=True), z=base_z)
    cavity_h = 8.2
    cavity_z = -1.6
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2.8, d - 2.8), cavity_h, both=True), z=cavity_z)
    s3d.cut(body, cavity)
    tube = s3d.at(s3d.extrude("tube", s3d.circle(6), cavity_h, both=True), z=cavity_z)
    s3d.join(body, tube)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(5), cavity_h, both=True), z=cavity_z)
    s3d.cut(body, bore)
    studs = s3d.at(s3d.extrude("stud", s3d.circle(stud_d), stud_h, both=True), z=4.8)
    studs = s3d.at(studs, on=s3d.ring(4, pitch_r, start=45))
    s3d.join(body, studs)
    small_bores = s3d.at(s3d.extrude("small_bore", s3d.circle(2.8), 0.9, both=True), z=2.95)
    small_bores = s3d.at(small_bores, on=s3d.ring(4, pitch_r, start=45))
    s3d.cut(body, small_bores)
    return body


def perforated_brick_strip(
    name, length=117, width=15.6, thickness=5, pitch=7.8, stud_d=4.8, stud_h=1.8, wall=1.4, bore_d=5, tube_d=6
):
    count = round(length / pitch)
    base_h = thickness - stud_h
    body = s3d.at(s3d.extrude(name, s3d.rect(length, width), base_h), z=-thickness / 2)
    body = underside_pocket(body, length, width, wall, stud_h, thickness)
    stud_frames = s3d.grid(count, 2, pitch, pitch)
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=stud_frames, z=thickness / 2 - stud_h)
    body = s3d.join(body, studs)
    body = stud_recesses(body, count, pitch, 2 * wall, thickness, stud_h)
    tube_frames = s3d.grid(count - 1, 1, pitch)
    tubes = s3d.at(s3d.cylinder("tube", tube_d, stud_h), on=tube_frames, z=-thickness / 2)
    body = s3d.join(body, tubes)
    return s3d.hole(body, bore_d, on=tube_frames)


def underside_pocket(body, length, width, wall, depth, thickness):
    frame = s3d.Frame((0, 0, -thickness / 2), normal=(0, 0, -1))
    return s3d.pocket(body, s3d.rect(length - 2 * wall, width - 2 * wall), depth=depth, on=frame)


def stud_recesses(body, count, pitch, diameter, thickness, stud_h):
    ceiling = s3d.Frame((0, 0, -thickness / 2 + stud_h), normal=(0, 0, -1))
    frames = s3d.grid(count, 2, pitch, pitch, on=ceiling)
    return s3d.hole(body, diameter, depth=stud_h / 2, on=frames)


def five_stud_brick(name, w=15.6, length=39, h=9.6, stud_d=4.8, stud_h=1.8, wall=1.4, pitch=7.8, bore_d=5, tube_d=6):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = s3d.at(body, z=-0.9)
    cavity = s3d.extrude("underside cavity", s3d.rect(w - 2 * wall, length - 2 * wall), 8.2, both=True)
    cavity = s3d.at(cavity, z=-1.6)
    s3d.cut(body, cavity)
    studs = s3d.at(s3d.cylinder("top stud", stud_d, stud_h), z=3.9)
    studs = s3d.at(studs, on=s3d.grid(2, 5, pitch, pitch))
    s3d.join(body, studs)
    add_tubes(body, tube_d, bore_d, pitch)
    return body


def add_tubes(body, tube_d, bore_d, pitch):
    tube = s3d.extrude("tube", s3d.circle(tube_d), 8.2, both=True)
    tube = s3d.cut(tube, s3d.extrude("tube bore", s3d.circle(bore_d), 8.2, both=True))
    tube = s3d.at(tube, z=-1.6)
    tubes = s3d.at(tube, on=s3d.grid(1, 4, 0, pitch))
    s3d.join(body, tubes)
    return body


def long_stud_brick(
    name, length=78, width=15.6, height=11.4, pitch=7.8, wall=1.4, stud_d=4.8, stud_h=1.8, tube_d=6, bore_d=5
):
    skirt_h = height - stud_h
    roof_z = height / 2 - stud_h
    cavity_h = skirt_h - wall
    body = s3d.at(s3d.extrude(name, s3d.rect(length, width), skirt_h), z=-height / 2)
    body = underside(body, length, width, wall, cavity_h, -height / 2)
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=s3d.grid(round(length / pitch), 2, pitch, pitch), z=roof_z)
    body = s3d.join(body, studs)
    body = support_tubes(body, round(length / pitch) - 1, pitch, tube_d, bore_d, cavity_h, -height / 2)
    return body


def underside(body, length, width, wall, depth, bottom):
    return s3d.pocket(
        body,
        s3d.rect(length - 2 * wall, width - 2 * wall),
        depth=depth,
        on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)),
    )


def support_tubes(body, count, pitch, diameter, bore, depth, bottom):
    tube = s3d.cylinder("clutch_tube", diameter, depth)
    tube = s3d.hole(tube, bore)
    tubes = s3d.at(tube, on=s3d.grid(count, 1, pitch), z=bottom)
    return s3d.join(body, tubes)


def fixed_pivot_brick(
    name, w=15.6, h=11.4, stud_d=4.8, stud_h=1.8, wall=1.4, bore_d=2.8, bore_depth=0.9, tube_d=6, tube_bore=5
):
    body_h = h - stud_h
    cavity_h = body_h - wall
    bottom = -h / 2
    top = bottom + body_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, w), body_h), z=bottom)
    body = hollow_body(body, w - 2 * wall, cavity_h, bottom)
    studs = s3d.extrude("stud", s3d.circle(stud_d), stud_h)
    studs = s3d.at(studs, on=s3d.ring(4, w / 4 * math.sqrt(2), start=45), z=top)
    body = s3d.join(body, studs)
    body = fixed_pivot_brick_stud_recesses(body, bore_d, bore_depth, w / 4 * math.sqrt(2), bottom + cavity_h)
    tube = s3d.at(s3d.extrude("central_tube", s3d.circle(tube_d), cavity_h), z=bottom)
    tube = s3d.hole(tube, tube_bore)
    return s3d.join(body, tube)


def hollow_body(ob, width, depth, bottom):
    tool = s3d.at(s3d.extrude("underside", s3d.rect(width, width), depth), z=bottom)
    return s3d.cut(ob, tool)


def fixed_pivot_brick_stud_recesses(ob, diameter, depth, radius, ceiling):
    frame = s3d.Frame((0, 0, ceiling), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=frame))
