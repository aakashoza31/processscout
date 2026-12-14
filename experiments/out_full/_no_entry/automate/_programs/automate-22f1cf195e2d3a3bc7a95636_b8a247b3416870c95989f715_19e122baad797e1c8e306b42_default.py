import sand3d as s3d
import math


def wheeled_cabinet():
    axle_carriage = axle_carriage_body()
    cabinet_carriage = carriage(axle_carriage, "cabinet_carriage", x=-54, y=41.51, z=24.98, ry=90)
    opposite_wheel_carriage = sliding_spinning_carriage(
        axle_carriage, "opposite_wheel_carriage", x=89.07, y=41.73, z=24.97, ry=-90
    )
    return s3d.assembly("wheeled_cabinet", axle_carriage, cabinet_carriage, opposite_wheel_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cabinet = s3d.at(cabinet_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cabinet, frame, kind="prismatic", range=(-29.5, 22.8))
    s3d.joint(f"{name}_spin", cabinet, frame, kind="continuous")
    return cabinet


def sliding_spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_carriage = s3d.at(opposite_wheel_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", wheel_carriage, frame, kind="prismatic", range=(0, 143.1))
    s3d.joint(f"{name}_spin", wheel_carriage, frame, kind="continuous")
    return wheel_carriage


def axle_carriage_body():
    axle_piece = s3d.transform(axle("axle"), x=8.3, y=41.73, z=24.97)
    wheel_piece = s3d.transform(wheel("wheel_1"), x=-71.5, y=41.51, z=24.98, rz=180)
    return s3d.group("axle_carriage", axle_piece, wheel_piece)


def cabinet_carriage_body(name):
    cabinet_piece = s3d.transform(cabinet(f"{name}_piece"), x=-112.23, y=-43.14, z=54.52, ry=-90)
    return s3d.group(name, cabinet_piece)


def opposite_wheel_carriage_body(name):
    wheel_piece = s3d.transform(wheel(f"{name}_piece"), z=17.5, ry=90)
    return s3d.group(name, wheel_piece)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 150.0, both=True), ry=90)


def wheel(name, width=35, diameter=50, wall=2.5, recess=30, hub=13, bore=10):
    r = diameter / 2
    front = width / 2
    shoulder = front - 2 * wall
    back = shoulder - 4 * wall
    end = back - 2 * wall
    inner = r - wall
    diagonal = wall * math.sqrt(2)
    corner = inner - diagonal
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (recess / 2, end),
                (r - 2 * wall, end),
                (r, back),
                (r, shoulder),
                (r - 2 * wall, front),
                (recess / 2, front),
                (recess / 2, shoulder),
                (0, shoulder),
                (0, shoulder - wall),
                (recess / 2 + wall, shoulder - wall),
                (recess / 2 + wall, front - wall),
                (corner, front - wall),
                (inner, front - wall - diagonal),
                (inner, end + wall + diagonal),
                (corner, end + wall),
                (recess / 2 + wall, end + wall),
                (recess / 2 + wall, back + wall),
                (0, back + wall),
                (0, back),
                (bore / 2, back),
                (bore / 2, -front),
                (hub / 2, -front),
                (hub / 2, back),
                (recess / 2, back),
            ]
        ),
    )
    return s3d.at(body, ry=90)


def cabinet(
    name, w=120, d=130, h=250, front_step=10, cheek=15, relief_d=52, bore_d=10, tab_w=5, tab_h=20, tab_x=34, tab_top=4
):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d - front_step), h, both=True), y=-front_step / 2)
    side_reliefs(body, w, cheek, relief_d)
    cross_bore(body, w - 2 * cheek, bore_d)
    tab = s3d.at(s3d.box("tab", tab_w, front_step, tab_h), x=tab_x, y=d / 2 - front_step / 2, z=h / 2 - tab_top - tab_h)
    return s3d.join(body, tab)


def side_reliefs(body, width, depth, diameter):
    s3d.hole(body, diameter, depth=depth, on=s3d.Frame((width / 2, 50.33, -121.03), normal=(1, 0, 0)))
    s3d.hole(body, diameter, depth=depth, on=s3d.Frame((-width / 2, 50.47, -119.99), normal=(-1, 0, 0)))


def cross_bore(body, length, diameter):
    s3d.hole(body, diameter, depth=length, on=s3d.Frame((length / 2, 43.14, -112.23), normal=(1, 0, 0)))
