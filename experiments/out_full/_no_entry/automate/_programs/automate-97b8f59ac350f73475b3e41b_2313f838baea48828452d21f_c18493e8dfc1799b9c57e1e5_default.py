import sand3d as s3d
import math


def cylindrical_feeder():
    part_c = part_c_body()
    left_support = support(part_c, "left_support", side=-1)
    hopper_carriage = carriage(part_c, "hopper_carriage", x=-0.02, y=0.04, z=434, rx=180)
    right_support = support(part_c, "right_support")
    return s3d.assembly("cylindrical_feeder", part_c, left_support, hopper_carriage, right_support)


def support(parent, name, side=1):
    frame = s3d.local(parent, 58.44 * side, 0.04, 406.38, 180, 0, 0)
    support = s3d.at(support_body(name), on=frame)
    s3d.joint(f"{name}_spin", support, frame, kind="continuous")
    return support


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(hopper_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(0, 53))
    return carriage


def part_c_body():
    base = s3d.transform(threaded_base("part_c_threaded_base"), x=-0.02, y=0.04, z=422.89)
    mount_1 = s3d.transform(flanged_mount("part_c_flanged_mount_1"), x=58.4, y=0.04, z=387.33, rx=180)
    mount_2 = s3d.transform(flanged_mount("part_c_flanged_mount_2"), x=-58.44, y=0.04, z=387.33, rx=180)
    body = s3d.group("part_c_body", base, mount_1, mount_2)
    return body


def support_body(name):
    piece = s3d.transform(support_rod(f"{name}_piece"), z=203.2)
    return s3d.group(name, piece)


def hopper_carriage_body(name):
    piece = s3d.transform(feeder_hopper(f"{name}_piece"), z=-127)
    return s3d.group(name, piece)


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 406.4, both=True))


def feeder_hopper(name):
    ob = s3d.extrude(name, s3d.circle(273.05), 304.8, both=True)
    s3d.hole(ob, 254.51)
    return s3d.at(ob)


def threaded_base(name, d=254.51, h=25.4, thread_d=251.46, pitch=8.51, bore_d=216.41):
    base = s3d.extrude(name, s3d.circle(d), h)
    groove_height = 2.03
    for level in (4.19, 12.7, 21.21):
        outer = s3d.at(s3d.extrude("groove_outer", s3d.circle(d), groove_height, both=True), z=level)
        inner = s3d.at(s3d.extrude("groove_inner", s3d.circle(thread_d), groove_height + 0.02, both=True), z=level)
        s3d.cut(outer, inner)
        s3d.cut(base, outer)
    recess = s3d.at(s3d.extrude("recess", s3d.circle(bore_d), 8.89), z=0)
    s3d.cut(base, recess)
    hole_d = 5
    group_pitch = 41.5
    group_offset = 59.5
    s3d.hole(base, hole_d, on=s3d.grid(2, 2, group_pitch, group_pitch).move(x=-group_offset))
    s3d.hole(base, hole_d, on=s3d.grid(2, 2, group_pitch, group_pitch).move(x=group_offset))
    return s3d.at(base, z=-h / 2)


def flanged_mount(
    name, flange_d=76.2, flange_t=12.7, tube_d=38.1, tube_h=50.8, bore_d=25.4, bolt_d=6.76, bolt_r=28.74, side_d=5.11
):
    bottom = -(flange_t + tube_h) / 2
    shoulder = bottom + flange_t
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), flange_t), z=bottom)
    tube = s3d.at(s3d.extrude("tube", s3d.circle(tube_d), tube_h), z=shoulder)
    body = s3d.join(flange, tube)
    bore(body, bore_d, tube_h)
    mounting_holes(body, bolt_d, bolt_r, flange_t, bottom)
    radial_hole(body, side_d, tube_d, bore_d, (flange_t + tube_h) / 2 - flange_t)
    return body


def bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))


def mounting_holes(body, diameter, radius, depth, bottom):
    return s3d.hole(body, diameter, depth=depth, on=s3d.ring(4, radius, start=45).move(z=bottom + depth))


def radial_hole(body, diameter, outer_d, inner_d, height):
    return s3d.hole(
        body,
        diameter,
        depth=(outer_d - inner_d) / 2 + diameter,
        on=s3d.Frame((0, outer_d / 2, height), normal=(0, 1, 0)),
    )
