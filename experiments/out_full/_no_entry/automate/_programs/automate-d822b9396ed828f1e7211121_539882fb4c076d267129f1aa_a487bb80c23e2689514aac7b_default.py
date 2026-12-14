import math
import sand3d as s3d


def wheel_and_axle():
    near_wheel = near_wheel_body()
    part_b_body = axle(near_wheel, "part_b_body", x=82.57, z=21.1, ry=-90)
    far_wheel = wheel(part_b_body, "far_wheel", z=167.1, rx=180, rz=-180)
    return s3d.assembly("wheel_and_axle", near_wheel, part_b_body, far_wheel)


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    far_wheel = s3d.at(far_wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", far_wheel, frame, kind="continuous")
    return far_wheel


def near_wheel_body():
    spoked_wheel_1 = s3d.transform(spoked_wheel("spoked_wheel_1"), x=83.57, y=0, z=21.1, rx=0, ry=0, rz=90)
    return s3d.group("near_wheel", spoked_wheel_1)


def part_b_body_body(name):
    part_b_body_piece = s3d.transform(part_b(f"{name}_piece"), x=0, y=0, z=82.55, rx=90, ry=0, rz=0)
    return s3d.group(name, part_b_body_piece)


def far_wheel_body(name):
    far_wheel_piece = s3d.transform(spoked_wheel(f"{name}_piece"), x=0, y=0, z=1, rx=90, ry=0, rz=90)
    return s3d.group(name, far_wheel_piece)


def spoked_wheel(
    name,
    d=39,
    width=20,
    rim_bore=35,
    inner_d=28.5,
    inner_bore=24.5,
    hub_d=5.5,
    nose_d=6.5,
    bore_d=4,
    spoke_width=2.4,
):
    back = -width / 2
    wall = (d - rim_bore) / 2
    web_front = wall / 4
    rim_front = width / 2 - bore_d
    profile = s3d.poly(
        [
            (d / 2, rim_front),
            (d / 2, back + wall / 2),
            s3d.arc(center=(d / 2 - wall / 2, back + wall / 2), r=wall / 2, start=0, end=-90),
            (inner_d / 2, back),
            s3d.arc(center=(inner_d / 2, back + wall), r=wall, start=-90, end=-180),
            (inner_bore / 2, web_front),
            (inner_d / 2, web_front),
            (inner_d / 2, back + wall),
            (rim_bore / 2, back + wall),
            (rim_bore / 2, rim_front),
        ]
    )
    wheel = s3d.revolve(name, profile)
    wheel = add_spokes(wheel, inner_bore / 2, spoke_width, wall / 2)
    rear_start = back + wall + wall / 4
    hub = s3d.at(s3d.cylinder("hub", hub_d, web_front - rear_start), z=rear_start)
    collar = s3d.at(s3d.cylinder("collar", nose_d + wall * 1.5, wall / 4), z=web_front)
    nose = s3d.at(s3d.cylinder("nose", nose_d, width / 2 - wall / 2), z=wall / 2)
    wheel = s3d.join(wheel, hub, collar, nose)
    wheel = blind_bore(wheel, bore_d, width / 2, 7.7)
    return s3d.at(wheel, rx=-90)


def add_spokes(ob, radius, w, thickness):
    spoke = s3d.at(s3d.extrude("spoke", s3d.rect(w, radius), thickness, both=True), y=radius / 2)
    return s3d.join(ob, s3d.at(spoke, on=s3d.ring(6, 0)))


def blind_bore(ob, d, front, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.Frame((0, 0, front)))


def part_b(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.18), 165.1, both=True), rx=90)
