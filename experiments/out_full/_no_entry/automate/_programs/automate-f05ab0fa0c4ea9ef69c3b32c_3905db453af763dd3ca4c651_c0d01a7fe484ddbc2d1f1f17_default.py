import math
import sand3d as s3d


def two_link_mechanism():
    main_arm = main_arm_body()
    pivot_body = spinning_body(main_arm, "pivot_body", x=9.12, y=-3.1, z=5, rx=-90, ry=39.64)
    secondary_arm_body = crank_arm(pivot_body, "secondary_arm_body", z=4.2, rx=180)
    return s3d.assembly("two_link_mechanism", main_arm, pivot_body, secondary_arm_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_body = s3d.at(pivot_body_fn(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", pivot_body, frame, kind="continuous")
    return pivot_body


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    secondary_arm_body = s3d.at(secondary_arm_body_fn(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", secondary_arm_body, frame, kind="continuous")
    return secondary_arm_body


def main_arm_body():
    long_link_piece = s3d.transform(long_link("main_arm_body_piece"), x=-6.88, y=-2.1, z=5, rx=0, ry=0, rz=0)
    return s3d.group("main_arm_body", long_link_piece)


def pivot_body_fn(name):
    pivot_body_piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=2.1, rx=90, ry=0, rz=0)
    return s3d.group(name, pivot_body_piece)


def secondary_arm_body_fn(name):
    secondary_arm_body_piece = s3d.transform(short_link(f"{name}_piece"), x=1.31, y=8.27, z=-1, rx=-90, ry=0, rz=-8.97)
    return s3d.group(name, secondary_arm_body_piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.0), 4.2, both=True), rx=90)


def short_link(name, width=6, thickness=2, length=22.75, upper_d=3.5, small_bore=2, large_bore=3):
    lower_r = width / 2
    upper_r = upper_d / 2
    bottom = -length / 2 + lower_r
    top = length / 2 - upper_r
    a = math.degrees(math.asin((lower_r - upper_r) / (top - bottom)))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, top), r=upper_r, start=a, end=180 - a),
            s3d.arc(center=(0, bottom), r=lower_r, start=180 - a, end=360 + a),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    drill_eyes(plate, small_bore, large_bore, top, bottom)
    return s3d.transform(plate, rx=90)


def drill_eyes(plate, small_bore, large_bore, top, bottom):
    s3d.hole(plate, small_bore, on=(0, top))
    s3d.hole(plate, large_bore, on=(0, bottom))


def long_link(name, length=38, thickness=2, height=10):
    left_x = -length / 2 + height / 2
    right_x = length / 2 - 3
    small_r = 3
    large_r = height / 2
    web = s3d.extrude(
        name,
        s3d.poly([(left_x, -large_r), (right_x, -small_r), (right_x, small_r), (left_x, large_r)]),
        thickness,
        both=True,
    )
    left_end = s3d.at(s3d.extrude("large_end", s3d.circle(large_r * 2), thickness, both=True), x=left_x)
    right_end = s3d.at(s3d.extrude("small_end", s3d.circle(small_r * 2), thickness, both=True), x=right_x)
    s3d.join(web, left_end, right_end)
    s3d.hole(web, 6, on=s3d.Frame((left_x, 0, 0)))
    s3d.hole(web, small_r, on=s3d.Frame((right_x, 0, 0)))
    return s3d.at(web, rx=90)
