import math
import sand3d as s3d


def toy_car():
    root = car_body_body()
    front_axle = spinning_axle(root, "front_axle", x=-0.25, y=23.3, z=7.6, ry=90)
    rear_axle = spinning_axle(root, "rear_axle", x=-0.25, y=-22.9, z=7.6, rx=-90, ry=-19.04, rz=-90)
    return s3d.assembly("toy_car", root, front_axle, rear_axle)


def spinning_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle_obj = s3d.at(axle_body(name), on=frame)
    s3d.joint(f"{name}_spin", axle_obj, frame, kind="continuous")
    return axle_obj


def car_body_body():
    wheel_1 = s3d.transform(wheel("wheel_1"), x=15, y=-22.9, z=7.6, rx=0, ry=0, rz=0)
    wheel_2 = s3d.transform(wheel("wheel_2"), x=-15.5, y=-22.9, z=7.6, rx=0, ry=0, rz=180)
    body_piece = s3d.transform(car_body("car_body"), x=0.2, y=-0.05, z=21, rx=0, ry=0, rz=0)
    wheel_3 = s3d.transform(wheel("wheel_3"), x=15, y=23.3, z=7.6, rx=0, ry=0, rz=0)
    wheel_4 = s3d.transform(wheel("wheel_4"), x=-15.5, y=23.3, z=7.6, rx=0, ry=0, rz=180)
    return s3d.group("car_body_body", wheel_1, wheel_2, body_piece, wheel_3, wheel_4)


def axle_body(name):
    piece = s3d.transform(axle(f"{name}_piece"), x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def wheel(name, width=7.5, diameter=14, bore_d=2.05):
    radius = diameter / 2
    bore_r = bore_d / 2
    profile = s3d.poly(
        [
            (bore_r, -width / 2),
            (bore_r, width / 2 - 1),
            (bore_r + 1, width / 2),
            (radius - 1, width / 2),
            (radius, width / 2 - 1),
            (radius, -width / 2),
        ]
    )
    body = s3d.revolve(name, profile)
    return s3d.at(body, ry=90)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.0), 38.0, both=True), rx=90)


def car_body(
    name,
    w=38.1,
    l=76.7,
    h=29.2,
    roof=11.6,
    floor=-13.4,
    hood=-0.9,
    step=-12.85,
    wheel_d=15,
    axle_d=2.4,
    wheel_pitch=46.2,
    wheel_mid=0.25,
    inset=1,
    window_h=10.25,
    nose_r=5,
    tail_r=3,
):
    outline = s3d.poly(
        [
            (-l / 2, floor),
            (l / 2 - tail_r, floor),
            s3d.arc(center=(l / 2 - tail_r, floor + tail_r), r=tail_r, start=270, end=360),
            (l / 2, roof - inset),
            s3d.arc(center=(l / 2 - inset, roof - inset), r=inset, start=0, end=90),
            (step, roof),
            (step, hood),
            (-l / 2 + nose_r, hood),
            s3d.arc(center=(-l / 2 + nose_r, hood - nose_r), r=nose_r, start=90, end=180),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    wheel_arches(body, w, wheel_d, wheel_pitch, wheel_mid, floor, 8)
    pins = s3d.extrude("axle", s3d.circle(axle_d), 23, both=True)
    s3d.hole(pins, 2.05)
    pins = s3d.at(pins, ry=90)
    s3d.join(body, s3d.at(pins, on=s3d.grid(1, 2, 0, wheel_pitch, on=s3d.Frame((0, wheel_mid, floor)))))
    side_windows(body, w, inset, window_h, 21.9, 18)
    s3d.pocket(
        body,
        s3d.rect(w - 2 * inset, window_h, r=inset),
        depth=inset,
        on=s3d.Frame((0, l / 2, (window_h - 2 * inset) / 2), (0, 1, 0)),
    )
    add_badge(body, roof, h / 2 - roof)
    return body


def wheel_arches(body, w, d, pitch, mid, z, depth):
    for direction in (-1, 1):
        frame = s3d.Frame((direction * w / 2, mid, z), (direction, 0, 0), up=(0, 0, 1))
        s3d.hole(body, d, depth=depth, on=s3d.grid(2, 1, pitch, on=frame))


def side_windows(body, w, depth, height, center, length):
    for direction in (-1, 1):
        frame = s3d.Frame((direction * w / 2, center, (height - 2 * depth) / 2), (direction, 0, 0), up=(0, 0, 1))
        s3d.pocket(body, s3d.rect(length, height, r=depth), depth=depth, on=frame)
        frame = s3d.Frame((direction * w / 2, 0, 0), (direction, 0, 0), up=(0, 0, 1))
        front = s3d.poly(
            [
                (direction * (-11.85), -0.9),
                (direction * 6.4, -0.9),
                (direction * 6.4, 9.35),
                s3d.spline(
                    [
                        (direction * 6.4, 9.35),
                        (direction * (-2.6), 8.35),
                        (direction * (-9), 5),
                        (direction * (-11.85), 0.1),
                    ]
                ),
            ]
        )
        s3d.pocket(body, front, depth=depth, on=frame)


def add_badge(body, z, height):
    outline = s3d.poly(
        [
            (8.2, 27.6),
            (6.1, 23.5),
            s3d.spline([(6.1, 23.5), (5.5, 20), (3, 17), (2, 12), (1.8, 7)]),
            (0.4, 8.2),
            (0.4, 10.7),
            (-2.8, 7),
            (-3.3, 8.1),
            (-2.8, 10.5),
            (-6.3, 8.2),
            (-7, 8.5),
            (-6.8, 9.5),
            (-2.2, 14.8),
            s3d.spline([(-2.2, 14.8), (-3.2, 16.1), (-6.1, 17.7), (-6.6, 18.7), (-4.5, 18.8), (-2.3, 17.9)]),
            (-1.8, 19),
            (0.3, 18.9),
            (0.3, 20.1),
            (-1.8, 22.8),
            (-4.5, 22.2),
            (-6.1, 20),
            (-7.2, 19.6),
            (-8.3, 20.5),
            (-7.9, 23.5),
            s3d.spline([(-7.9, 23.5), (-4, 26.4), (-1.8, 27.6), (-0.8, 29.3), (2.3, 30.5)]),
            (3, 31.4),
        ]
    )
    badge = s3d.at(s3d.extrude("badge", outline, height), z=z)
    s3d.join(body, badge)
