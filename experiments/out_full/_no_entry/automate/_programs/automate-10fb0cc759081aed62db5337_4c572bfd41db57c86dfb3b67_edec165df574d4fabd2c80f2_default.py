import math
import sand3d as s3d


def hand_crank():
    crank_assembly = crank_assembly_body()
    part_a_body = spinning_body(crank_assembly, "part_a_body", y=-34.6, z=22.25)
    return s3d.assembly("hand_crank", crank_assembly, part_a_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(part_a_body_func(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_a_body, frame, kind="continuous")
    return part_a_body


def crank_assembly_body():
    crank_arm_1 = s3d.transform(crank_arm("crank_arm_1_piece"), x=-0.67, y=-0.23, z=41.13)
    crank_arm_2 = s3d.transform(crank_arm("crank_arm_2_piece"), x=0, y=0.33, z=41.3)
    wheel_piece = s3d.transform(crank_wheel("crank_wheel_piece"), x=0, y=-21.9, z=19.08, rx=90)
    return s3d.group("crank_assembly", crank_arm_1, crank_arm_2, wheel_piece)


def part_a_body_func(name):
    part_a_body_piece = s3d.transform(crank_shaft(f"{name}_piece"), z=19.05, ry=90)
    return s3d.group(name, part_a_body_piece)


def crank_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(9.53), 38.1, both=True), ry=90)


def crank_arm(name, thickness=6.35, eye_d=19.05, shank_w=6.35, eye_bore=12.7, pin_bore=3.17):
    large_y = -34.93
    small_y = 41.27
    shank_len = small_y - large_y
    pin_outer = shank_w
    body = s3d.at(s3d.cylinder(name + "_eye", eye_d, thickness), z=-thickness / 2, y=large_y)
    bar = s3d.at(
        s3d.extrude(name + "_bar", s3d.rect(shank_w, shank_len), thickness, both=True), y=(large_y + small_y) / 2
    )
    tip = s3d.at(s3d.cylinder(name + "_tip", pin_outer, thickness), z=-thickness / 2, y=small_y)
    s3d.join(body, bar, tip)
    s3d.hole(body, eye_bore, on=(0, large_y))
    s3d.hole(body, pin_bore, on=(0, small_y))
    return body


def crank_wheel(name, d=44.45, width=38.1, bore_d=9.53):
    small_d = d * 25.4 / 44.45
    mid_d = d * 34.92 / 44.45
    short_len = width / 3
    mid_len = width * 9.52 / 38.1
    long_len = width * 15.88 / 38.1
    large = s3d.at(s3d.extrude("large", s3d.circle(d), long_len, both=True), rx=90, y=11.11)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(mid_d), mid_len, both=True), rx=90, y=-1.59)
    small = s3d.at(s3d.extrude("small", s3d.circle(small_d), short_len, both=True), rx=90, y=-12.7)
    wheel = s3d.join(large, middle, small)
    drill_depth = width / 3
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), drill_depth, both=True), rx=90, y=12.7, z=12.7)
    point_len = (bore_d / 2) / math.tan(math.radians(59))
    point = s3d.at(s3d.cone("point", bore_d, point_len), rx=90, y=4.92, z=12.7)
    wheel = s3d.cut(wheel, bore, point)
    return wheel
